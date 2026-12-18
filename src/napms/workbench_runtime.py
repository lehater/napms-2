"""Actor-scoped Workbench snapshots, saved results, and accountability."""
import json
import sqlite3
from threading import Lock
from uuid import uuid4

from pydantic import Field, field_validator

from .domain import Problem, now
from .workbench import CompareInput, Input, compare


class SaveInput(Input):
    comparisonId: str = Field(min_length=1, max_length=128)
    attemptId: str = Field(pattern=r"^[a-zA-Z0-9._~-]{1,128}$")
    name: str = Field(min_length=1, max_length=300)

    @field_validator("name")
    @classmethod
    def named(cls, value):
        if not value.strip() or "\0" in value:
            raise ValueError("A nonblank name is required")
        return value


def require_actor(c, actor):
    if not c.execute("SELECT 1 FROM actors WHERE id = ?", (actor,)).fetchone():
        raise Problem(401, "UNAUTHENTICATED", "Valid bearer credential required")


def evidence(c, actor, action, scope, outcome, *, at=None, intent=None, result_id=None):
    inserted = c.execute(
        """INSERT INTO workbench_evidence
           (actor_id, occurred_at, authority, action, scope, outcome, comparison_id, name, result_id)
           VALUES (?, ?, 'authenticated-operator', ?, ?, ?, ?, ?, ?)""",
        (actor, at or now(), action, scope, outcome, intent.comparisonId if intent else None,
         intent.name if intent else None, result_id),
    )
    if inserted.rowcount != 1:
        raise sqlite3.IntegrityError("Workbench evidence was not written")


def resolve(c, actor, attempt_id):
    attempt = c.execute(
        """SELECT * FROM workbench_evidence
           WHERE actor_id = ? AND action = 'save' AND scope = ?
             AND outcome IN ('committed', 'notRetained')""", (actor, attempt_id),
    ).fetchone()
    result = c.execute(
        "SELECT * FROM workbench_results WHERE actor_id = ? AND attempt_id = ?", (actor, attempt_id),
    ).fetchone()
    if attempt is None:
        return ("accountabilityIncomplete" if result else "unresolved"), attempt, result
    if attempt["outcome"] == "notRetained" and result is None:
        return "notRetained", attempt, result
    if (result and attempt["outcome"] == "committed" and attempt["result_id"] == result["id"]
            and attempt["comparison_id"] == result["comparison_id"] and attempt["name"] == result["name"]):
        return "committed", attempt, result
    return "accountabilityIncomplete", attempt, result


def hidden_reference():
    return Problem(404, "NOT_FOUND", "Workbench reference not found")


def accountability_incomplete():
    return Problem(503, "ACCOUNTABILITY_INCOMPLETE", "Save outcome requires reconciliation")


class Workbench:
    def __init__(self, db):
        self.db = db
        self.slots: dict[str, tuple[str, str]] = {}
        self.lock = Lock()

    def compare(self, actor: str, data: CompareInput):
        with self.db.transaction() as c:
            require_actor(c, actor)
        result = compare(data)
        comparison_id = str(uuid4())
        # Serialize once, before publication. Save consumes these exact bytes.
        payload = json.dumps(result, separators=(",", ":"), allow_nan=False)
        with self.lock:
            self.slots[actor] = comparison_id, payload
        return {"comparisonId": comparison_id, **result}

    def save(self, actor: str, data: SaveInput):
        try:
            return self._save(actor, data)
        except sqlite3.Error:
            raise Problem(503, "SAVE_UNRESOLVED", "Check or retry the same save attempt") from None

    def _save(self, actor, data):
        with self.db.transaction(write=True) as c:
            require_actor(c, actor)
            status, attempt, result = resolve(c, actor, data.attemptId)
            if status == "accountabilityIncomplete":
                raise accountability_incomplete()
            if attempt and (attempt["comparison_id"], attempt["name"]) != (data.comparisonId, data.name):
                evidence(c, actor, "save", data.attemptId, "intentConflict", intent=data)
                error = Problem(409, "ATTEMPT_CONFLICT", "Save attempt has a different intent")
            elif status == "committed":
                return 200, {"resultId": result["id"]}
            else:
                with self.lock:
                    slot = self.slots.get(actor)
                if status == "notRetained" or slot is None or slot[0] != data.comparisonId:
                    if status != "notRetained":
                        evidence(c, actor, "save", data.attemptId, "notRetained", intent=data)
                    error = Problem(409, "COMPARISON_UNAVAILABLE", "Compare again before saving")
                else:
                    return 201, {"resultId": self._retain(c, actor, data, slot[1])}
        # Persist the attributable failure before returning it.
        raise error

    def _retain(self, c, actor, data, payload):
        try:
            result_id = str(uuid4())
            at = now()
            inserted = c.execute(
                """INSERT INTO workbench_results
                   (id, actor_id, attempt_id, comparison_id, name, created_at, payload)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (result_id, actor, data.attemptId, data.comparisonId, data.name, at, payload),
            )
            if inserted.rowcount != 1:
                raise sqlite3.IntegrityError("Workbench result was not written")
            evidence(c, actor, "save", data.attemptId, "committed",
                     at=at, intent=data, result_id=result_id)
            if resolve(c, actor, data.attemptId)[0] != "committed":
                raise sqlite3.IntegrityError("Workbench save and evidence do not agree")
        except sqlite3.Error:
            # The enclosing transaction rolls back before this response is sent.
            raise Problem(503, "SAVE_NOT_RETAINED", "Save did not commit") from None
        return result_id

    def attempt(self, actor, attempt_id):
        with self.db.transaction() as c:
            require_actor(c, actor)
            status, _, result = resolve(c, actor, attempt_id)
            if status == "committed":
                return {"status": status, "resultId": result["id"]}
            if status != "unresolved":
                return {"status": status}
        self._reject(actor, "readAttempt", attempt_id)

    def retrieve(self, actor, result_id):
        with self.db.transaction() as c:
            require_actor(c, actor)
            result = c.execute(
                "SELECT * FROM workbench_results WHERE id = ? AND actor_id = ?", (result_id, actor),
            ).fetchone()
            if result:
                if resolve(c, actor, result["attempt_id"])[0] != "committed":
                    raise accountability_incomplete()
                return {"resultId": result["id"], "comparisonId": result["comparison_id"],
                        "name": result["name"], "createdAt": result["created_at"],
                        **json.loads(result["payload"])}
        self._reject(actor, "readResult", result_id)

    def _reject(self, actor, action, reference):
        # Record the denied scope without checking whether another actor owns it.
        with self.db.transaction(write=True) as c:
            evidence(c, actor, action, reference, "notVisible")
        raise hidden_reference()
