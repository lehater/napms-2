"""Normalized Workbench operands and exact, bounded comparison."""
from collections import defaultdict
from dataclasses import dataclass
from ipaddress import IPv4Address
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .domain import Problem

SEMANTIC_VERSION = "ipv4-traffic-v1"
PORT_PROTOCOLS = {6: "tcp", 17: "udp"}
PROTOCOL_ONLY = frozenset({1, 2, 4, 41, 47, 50, 51, 89})
MAX_FRAGMENTS = 128
MAX_REGIONS = 4096
MAX_WORK = 250_000
MAX_CONTRIBUTORS = 32_768

Interval = tuple[int, int]
Port = Annotated[int, Field(ge=0, le=65535)]
Identifier = Annotated[str, Field(min_length=1, max_length=128, pattern=r"\S")]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Addresses(Input):
    start: str = Field(max_length=45)
    end: str = Field(max_length=45)

    def interval(self) -> Interval:
        try:
            low, high = (int(IPv4Address(value)) for value in (self.start, self.end))
        except ValueError:
            raise Problem(422, "INVALID_INPUT", "Expected an inclusive dotted IPv4 interval") from None
        if low > high:
            raise Problem(422, "INVALID_INPUT", "Address interval is reversed")
        return low, high


class Ports(Input):
    start: Port
    end: Port

    @model_validator(mode="after")
    def ordered(self):
        if self.start > self.end:
            raise ValueError("Port interval is reversed")
        return self

    def interval(self) -> Interval:
        return self.start, self.end


class PortTraffic(Input):
    kind: Literal["tcp", "udp"]
    sourcePorts: Ports
    destinationPorts: Ports


class ProtocolTraffic(Input):
    kind: Literal["protocol-only"]
    ipProtocol: int = Field(ge=0, le=255)


class Fragment(Input):
    id: Identifier
    source: Addresses
    destination: Addresses
    traffic: Annotated[PortTraffic | ProtocolTraffic, Field(discriminator="kind")]


class Operand(Input):
    label: str | None = Field(default=None, max_length=300)
    assertionContext: str | None = Field(default=None, max_length=10_000)
    interpretation: str = Field(default=SEMANTIC_VERSION, max_length=128)
    fragments: list[Fragment]

    @model_validator(mode="after")
    def unique_ids(self):
        if len({item.id for item in self.fragments}) != len(self.fragments):
            raise ValueError("Fragment IDs must be unique within an operand")
        return self


class CompareInput(Input):
    a: Operand
    b: Operand


@dataclass(frozen=True)
class Box:
    operand: str
    fragment_id: str
    intervals: tuple[Interval, ...]


def normalized(fragment: Fragment, operand: str) -> tuple[int, Box]:
    traffic = fragment.traffic
    intervals = (fragment.source.interval(), fragment.destination.interval())
    if isinstance(traffic, PortTraffic):
        protocol = 6 if traffic.kind == "tcp" else 17
        intervals += (traffic.sourcePorts.interval(), traffic.destinationPorts.interval())
    else:
        protocol = traffic.ipProtocol
        if protocol in PORT_PROTOCOLS:
            intervals += ((0, 65535), (0, 65535))
        elif protocol not in PROTOCOL_ONLY:
            raise Problem(422, "UNSUPPORTED_SEMANTICS", "Unsupported IP protocol selector")
    return protocol, Box(operand, fragment.id, intervals)


def wire_interval(interval, convert):
    return {"start": convert(interval[0]), "end": convert(interval[1])}


def sector(protocol, coordinates, boxes):
    traffic = {"kind": "protocol-only", "ipProtocol": protocol}
    if protocol in PORT_PROTOCOLS:
        traffic = {
            "kind": PORT_PROTOCOLS[protocol],
            "sourcePorts": wire_interval(coordinates[2], int),
            "destinationPorts": wire_interval(coordinates[3], int),
        }
    operands = {box.operand for box in boxes}
    return {
        "source": wire_interval(coordinates[0], lambda value: str(IPv4Address(value))),
        "destination": wire_interval(coordinates[1], lambda value: str(IPv4Address(value))),
        "traffic": traffic,
        "membership": "both" if len(operands) == 2 else ("onlyA" if "a" in operands else "onlyB"),
        "contributors": [
            {"operand": box.operand, "fragmentId": box.fragment_id}
            for box in sorted(boxes, key=lambda value: (value.operand, value.fragment_id))
        ],
    }


def limit_exceeded():
    return Problem(422, "EVALUATION_LIMIT", "Exact comparison exceeds the Workbench pilot limit")


def compare(data: CompareInput) -> dict:
    if data.a.interpretation != data.b.interpretation:
        raise Problem(422, "INCOMPATIBLE_OPERANDS", "Operands have different interpretations")
    if data.a.interpretation != SEMANTIC_VERSION:
        raise Problem(422, "UNSUPPORTED_SEMANTICS", "Unsupported operand interpretation")

    by_protocol: dict[int, list[Box]] = defaultdict(list)
    for side, operand in (("a", data.a), ("b", data.b)):
        if len(operand.fragments) > MAX_FRAGMENTS:
            raise limit_exceeded()
        for fragment in operand.fragments:
            protocol, box = normalized(fragment, side)
            by_protocol[protocol].append(box)

    regions = []
    remaining_work = MAX_WORK
    remaining_contributors = MAX_CONTRIBUTORS

    def sweep(protocol, boxes, prefix=()):
        nonlocal remaining_work, remaining_contributors
        remaining_work -= len(boxes)
        if remaining_work < 0:
            raise limit_exceeded()
        axis = len(prefix)
        if axis == (4 if protocol in PORT_PROTOCOLS else 2):
            remaining_contributors -= len(boxes)
            if len(regions) >= MAX_REGIONS or remaining_contributors < 0:
                raise limit_exceeded()
            regions.append(sector(protocol, prefix, boxes))
            return

        changes = defaultdict(list)
        for box in boxes:
            start, end = box.intervals[axis]
            changes[start].append((box, True))
            changes[end + 1].append((box, False))
        cuts = sorted(changes)
        active = set()
        for start, next_start in zip(cuts, cuts[1:]):
            for box, enters in changes[start]:
                if enters:
                    active.add(box)
                else:
                    active.remove(box)
            if active:
                sweep(protocol, active, (*prefix, (start, next_start - 1)))

    for protocol, boxes in sorted(by_protocol.items()):
        sweep(protocol, boxes)
    return {
        "semanticVersion": SEMANTIC_VERSION,
        "a": data.a.model_dump(exclude_none=True),
        "b": data.b.model_dump(exclude_none=True),
        "regions": regions,
    }
