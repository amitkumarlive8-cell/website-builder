# Anti Patterns

## Hardcoded Paths

Bad:
C:/Users/.../model

Good:
Read from configuration.

---

## Giant Memory Files

Bad:
One memory.md with everything.

Good:
Separate context, memory, knowledge, and lessons.

---

## Direct File Deletion

Bad:
Delete files immediately.

Good:
Require confirmation and audit logging.
