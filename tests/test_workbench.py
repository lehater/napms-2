from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from ipaddress import IPv4Address
from itertools import product
from random import Random
from threading import Barrier

import pytest
from fastapi.testclient import TestClient

from napms.dev import load_credentials
from napms.http import create_app
from napms.workbench import CompareInput, compare
from conftest import auth

COMPARE = "/workbench/comparisons"
SAVED = "/workbench/saved-comparisons"
ATTEMPTS = "/workbench/save-attempts"


def interval(start, end):
    return {"start": start, "end": end}


def fragment(ref, low, high, source=10):
    return {
        "id": ref,
        "source": interval(f"192.0.2.{source}", f"192.0.2.{source}"),
        "destination": interval("198.51.100.10", "198.51.100.10"),
        "traffic": {"kind": "tcp", "sourcePorts": interval(50000, 50000),
                    "destinationPorts": interval(low, high)},
    }


def operands(a, b):
    return {"a": {"label": "A", "fragments": a}, "b": {"label": "B", "fragments": b}}


def witness():
    return operands([fragment("A1", 80, 82), fragment("A2", 443, 443, 20)],
                    [fragment("B1", 81, 83), fragment("B2", 443, 443, 20)])


def submit(env, payload):
    response = env[3].post(COMPARE, json=payload, headers=auth(env, "requester"))
    assert response.status_code == 200, response.text
    return response.json()


def summary(result):
    return [(row["source"]["start"], row["traffic"]["destinationPorts"],
             row["membership"], [(c["operand"], c["fragmentId"]) for c in row["contributors"]])
            for row in result["regions"]]


def test_documented_overlap_and_reversal(env):
    payload = witness()
    assert summary(submit(env, payload)) == [
        ("192.0.2.10", interval(80, 80), "onlyA", [("a", "A1")]),
        ("192.0.2.10", interval(81, 82), "both", [("a", "A1"), ("b", "B1")]),
        ("192.0.2.10", interval(83, 83), "onlyB", [("b", "B1")]),
        ("192.0.2.20", interval(443, 443), "both", [("a", "A2"), ("b", "B2")]),
    ]
    assert [row[2:] for row in summary(submit(env, {"a": payload["b"], "b": payload["a"]}))] == [
        ("onlyB", [("b", "A1")]), ("both", [("a", "B1"), ("b", "A1")]),
        ("onlyA", [("a", "B1")]), ("both", [("a", "B2"), ("b", "A2")]),
    ]


def test_equivalence_contributors_and_joint_coordinates(env):
    payload = operands([fragment("x", 80, 83), fragment("y", 81, 82)],
                       [fragment("x", 82, 83), fragment("y", 80, 81)])
    assert all(row[2] == "both" for row in summary(submit(env, payload)))
    assert summary(submit(env, payload))[2][3] == [("a", "x"), ("a", "y"), ("b", "x")]
    payload = operands([fragment("x", 80, 80), fragment("y", 81, 81, 20)],
                       [fragment("x", 81, 81), fragment("y", 80, 80, 20)])
    assert [row[2] for row in summary(submit(env, payload))] == ["onlyA", "onlyB", "onlyB", "onlyA"]


def test_port_zero_protocol_only_and_boundary_addresses(env):
    a = fragment("selector", 0, 0)
    a["source"] = interval("255.255.255.255", "255.255.255.255")
    b = deepcopy(a)
    a["traffic"] = {"kind": "protocol-only", "ipProtocol": 6}
    b["traffic"]["sourcePorts"] = interval(0, 65535)
    result = submit(env, operands([a], [b]))
    assert [row[2] for row in summary(result)] == ["both", "onlyA"]
    assert summary(result)[0][1] == interval(0, 0)
    assert summary(result)[1][1] == interval(1, 65535)
    assert result["a"]["fragments"][0]["traffic"] == a["traffic"]
    a["traffic"]["ipProtocol"] = 1
    assert submit(env, operands([a], []))["regions"][0]["traffic"] == a["traffic"]


@pytest.mark.parametrize(("alter", "code"), [
    (lambda value: value["a"]["fragments"][0]["traffic"].update(destinationPorts=interval(4, 3)),
     "INVALID_INPUT"),
    (lambda value: value["a"]["fragments"][0]["source"].update(start="2001:db8::1"), "INVALID_INPUT"),
    (lambda value: value["a"]["fragments"][0].update(condition="private input"), "UNSUPPORTED_SEMANTICS"),
    (lambda value: value["a"]["fragments"][0].update(traffic={"kind": "protocol-only", "ipProtocol": 132}),
     "UNSUPPORTED_SEMANTICS"),
    (lambda value: value["a"].update(interpretation="other"), "INCOMPATIBLE_OPERANDS"),
    (lambda value: value["a"]["fragments"].append(value["a"]["fragments"][0]), "INVALID_INPUT"),
])
def test_failure_never_replaces_valid_empty_comparison(env, alter, code):
    empty = submit(env, operands([], []))
    assert empty["regions"] == []
    request = witness()
    alter(request)
    response = env[3].post(COMPARE, json=request, headers=auth(env, "requester"))
    assert response.status_code == 422
    assert response.json()["error"]["code"] == code
    assert "private input" not in response.text
    assert save(env, empty).status_code == 201


def points(item):
    ranges = []
    for bounds in (item["source"], item["destination"], item["traffic"]["sourcePorts"],
                   item["traffic"]["destinationPorts"]):
        start, end = bounds["start"], bounds["end"]
        if isinstance(start, str):
            start, end = int(IPv4Address(start)), int(IPv4Address(end))
        ranges.append(range(start, end + 1))
    return product(*ranges)


def test_scoped_atoms_against_independent_point_oracle():
    rng = Random(226)
    for _ in range(256):
        payload = operands([], [])
        expected = {}
        for side in payload:
            for index in range(rng.randrange(7)):
                item = fragment(str(index), 0, 0)
                for fields, key, prefix in (
                    (item, "source", "192.0.2."), (item, "destination", "198.51.100."),
                    (item["traffic"], "sourcePorts", ""), (item["traffic"], "destinationPorts", ""),
                ):
                    low, high = sorted(rng.choices(range(4), k=2))
                    fields[key] = interval(f"{prefix}{low}", f"{prefix}{high}") if prefix else interval(low, high)
                payload[side]["fragments"].append(item)
                for point in points(item):
                    expected.setdefault(point, set()).add((side, item["id"]))
        for reverse in (False, True):
            inputs = {"a": payload["b"], "b": payload["a"]} if reverse else payload
            actual = {}
            for row in compare(CompareInput.model_validate(inputs))["regions"]:
                members = {(member["operand"], member["fragmentId"]) for member in row["contributors"]}
                sides = {side for side, _ in members}
                assert row["membership"] == {frozenset({"a"}): "onlyA", frozenset({"b"}): "onlyB",
                                             frozenset({"a", "b"}): "both"}[frozenset(sides)]
                for point in points(row):
                    assert point not in actual
                    actual[point] = members if not reverse else {
                        ("b" if side == "a" else "a", ref) for side, ref in members
                    }
            assert actual == expected


def stripes(width):
    payload = operands([], [])
    for axis, (key, prefix) in enumerate((
        ("source", "192.0.2."), ("destination", "198.51.100."),
        ("sourcePorts", ""), ("destinationPorts", ""),
    )):
        for coordinate in range(width):
            item = fragment(f"{axis}-{coordinate}", 0, width - 1)
            item["source"] = interval("192.0.2.0", f"192.0.2.{width - 1}")
            item["destination"] = interval("198.51.100.0", f"198.51.100.{width - 1}")
            item["traffic"]["sourcePorts"] = interval(0, width - 1)
            fields = item if prefix else item["traffic"]
            value = f"{prefix}{coordinate}" if prefix else coordinate
            fields[key] = interval(value, value)
            payload["a" if axis < 2 else "b"]["fragments"].append(item)
    return payload


def test_dense_success_and_hard_limit_through_api(env):
    dense = submit(env, stripes(8))
    assert len(dense["regions"]) == 4096
    assert all(row["membership"] == "both" and len(row["contributors"]) == 4 for row in dense["regions"])
    response = env[3].post(COMPARE, json=stripes(9), headers=auth(env, "requester"))
    assert response.status_code == 422
    assert response.json() == {"error": {"code": "EVALUATION_LIMIT",
                                         "message": "Exact comparison exceeds the Workbench pilot limit"}}
    stored = save(env, dense).json()
    assert env[3].get(f"{SAVED}/{stored['resultId']}", headers=auth(env, "requester")).json()["regions"] == dense["regions"]


def save(env, comparison, attempt="attempt-1", name="Changes", **extra):
    return env[3].post(SAVED, headers=auth(env, "requester"),
                       json={"comparisonId": comparison["comparisonId"], "attemptId": attempt, "name": name, **extra})


def test_authenticated_save_reopen_retry_and_actor_isolation(env):
    db, credentials_path, _, client, _ = env
    owner = auth(env, "requester")
    other = auth(env, "decider")
    assert client.post(COMPARE, json=witness()).status_code == 401
    assert client.post(SAVED, json={}).status_code == 401
    assert client.get(f"{SAVED}/unknown").status_code == 401
    assert client.get(f"{ATTEMPTS}/attempt-1").status_code == 401
    assert client.get(f"{ATTEMPTS}/attempt-1?unexpected=1").status_code == 401
    assert client.get(f"{ATTEMPTS}/attempt-1?unexpected=1", headers=owner).status_code == 422
    payload = witness()
    payload["a"]["assertionContext"] = "Claim supplied by the operator"
    inspected = submit(env, payload)

    # Check before the first save arrives, and then discard its response.
    unknown = client.get(f"{ATTEMPTS}/attempt-1", headers=owner)
    assert unknown.status_code == 404
    assert save(env, inspected).status_code == 201

    with TestClient(create_app(db, load_credentials(credentials_path), shared_read=True)) as reopened:
        status = reopened.get(f"{ATTEMPTS}/attempt-1", headers=owner).json()
        result_id = status["resultId"]
        assert status["status"] == "committed"
        retrieval = reopened.get(f"{SAVED}/{result_id}", headers=owner)
        assert retrieval.headers["Cache-Control"] == "no-store"
        stored = retrieval.json()
        assert {k: stored[k] for k in inspected} == inspected
        assert stored["name"] == "Changes" and stored["createdAt"]
        intent = {"comparisonId": inspected["comparisonId"], "attemptId": "attempt-1", "name": "Changes"}
        retry = reopened.post(SAVED, headers=owner, json=intent)
        assert retry.status_code == 200 and retry.json() == {"resultId": result_id}
        for path, absent in ((f"{ATTEMPTS}/attempt-1", f"{ATTEMPTS}/missing"),
                             (f"{SAVED}/{result_id}", f"{SAVED}/missing")):
            denied = reopened.get(path, headers=other)
            assert denied.status_code == 404
            assert denied.json() == reopened.get(absent, headers=other).json()
        stale = reopened.post(SAVED, headers=owner, json={**intent, "attemptId": "after-restart"})
        assert stale.json()["error"]["code"] == "COMPARISON_UNAVAILABLE"
        assert reopened.get(f"{ATTEMPTS}/after-restart", headers=owner).json() == {"status": "notRetained"}

    with db.transaction() as c:
        assert c.execute("SELECT COUNT(*) FROM workbench_results").fetchone()[0] == 1
        rows = [tuple(row) for row in c.execute(
            "SELECT action, outcome, authority FROM workbench_evidence WHERE outcome != 'notRetained'")]
        assert rows.count(("save", "committed", "authenticated-operator")) == 1
        assert rows.count(("readAttempt", "notVisible", "authenticated-operator")) == 3
        assert rows.count(("readResult", "notVisible", "authenticated-operator")) == 2


def test_stale_context_cannot_be_substituted_and_attempt_binds_intent(env):
    request = witness()
    first = submit(env, request)
    assert save(env, first, assertionContext="replacement").status_code == 422
    request["b"]["assertionContext"] = "Different operator claim"
    current = submit(env, request)
    assert first["regions"] == current["regions"]
    assert save(env, first).json()["error"]["code"] == "COMPARISON_UNAVAILABLE"
    assert save(env, current).json()["error"]["code"] == "ATTEMPT_CONFLICT"
    stored = save(env, current, "current")
    assert stored.status_code == 201
    assert save(env, current, "current", name="Different").json()["error"]["code"] == "ATTEMPT_CONFLICT"
    assert save(env, current, "deliberate-new-save").json() != stored.json()


def test_concurrent_retries_commit_one_result(env):
    inspected = submit(env, witness())
    barrier = Barrier(2)

    def send():
        barrier.wait(timeout=10)
        return save(env, inspected)

    with ThreadPoolExecutor(max_workers=2) as pool:
        calls = [pool.submit(send) for _ in range(2)]
        one, two = [call.result(timeout=20) for call in calls]
    assert sorted([one.status_code, two.status_code]) == [200, 201]
    assert one.json() == two.json()
    with env[0].transaction() as c:
        assert c.execute("SELECT COUNT(*) FROM workbench_results").fetchone()[0] == 1
        assert c.execute("SELECT COUNT(*) FROM workbench_evidence").fetchone()[0] == 1


def test_failed_evidence_rolls_back_and_anomaly_is_explicit(env):
    inspected = submit(env, witness())
    with env[0].transaction(write=True) as c:
        c.execute("""CREATE TRIGGER reject_workbench_evidence BEFORE INSERT ON workbench_evidence
                     WHEN NEW.outcome = 'committed' BEGIN SELECT RAISE(FAIL, 'test'); END""")
    failed = save(env, inspected)
    assert failed.status_code == 503
    assert failed.json()["error"]["code"] == "SAVE_NOT_RETAINED"
    with env[0].transaction(write=True) as c:
        assert c.execute("SELECT COUNT(*) FROM workbench_results").fetchone()[0] == 0
        c.execute("DROP TRIGGER reject_workbench_evidence")
    saved = save(env, inspected)
    assert saved.status_code == 201

    with env[0].transaction(write=True) as c:
        c.execute("DELETE FROM workbench_evidence WHERE outcome = 'committed'")
    owner = auth(env, "requester")
    assert env[3].get(f"{ATTEMPTS}/attempt-1", headers=owner).json() == {"status": "accountabilityIncomplete"}
    assert save(env, inspected).json()["error"]["code"] == "ACCOUNTABILITY_INCOMPLETE"
    result_id = saved.json()["resultId"]
    assert env[3].get(f"{SAVED}/{result_id}", headers=owner).json()["error"]["code"] == "ACCOUNTABILITY_INCOMPLETE"


def test_v10_upgrade_is_additive_and_reopen_survives_initialize(env):
    db = env[0]
    with db.transaction(write=True) as c:
        c.execute("DROP TABLE workbench_results")
        c.execute("DROP TABLE workbench_evidence")
        c.execute("PRAGMA user_version=10")
        previous = [tuple(row) for row in c.execute("SELECT * FROM interaction_revisions")]
    db.initialize()
    inspected = submit(env, witness())
    result_id = save(env, inspected).json()["resultId"]
    db.initialize()
    assert env[3].get(f"{SAVED}/{result_id}", headers=auth(env, "requester")).status_code == 200
    with db.transaction() as c:
        assert [tuple(row) for row in c.execute("SELECT * FROM interaction_revisions")] == previous
