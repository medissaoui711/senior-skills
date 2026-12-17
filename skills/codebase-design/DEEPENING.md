# Deepening a Module Cluster

Use the vocabulary in [SKILL.md](SKILL.md): module, interface, seam, adapter.

## Dependency categories

Classify dependencies before deciding how to deepen a cluster. The category influences the appropriate test strategy.

### 1. In-process

Pure computation and in-memory state without I/O. Modules can often be combined and tested directly through the resulting interface.

### 2. Local-substitutable

Dependencies with a local test substitute, such as an in-memory filesystem or local database emulator. Use the substitute in the test suite when it accurately represents the behavior relied upon.

### 3. Remote but owned

Services controlled by the same organization but accessed over a network. Consider a port at the seam, with a production transport adapter and an in-memory test adapter. Introduce this abstraction only when it reduces real coupling.

### 4. True external

Third-party services outside the team's control. Inject a narrow dependency interface and use a test double that models the behavior the module actually relies upon. Keep contract or sandbox tests where mocks cannot establish compatibility.

## Seam discipline

- Do not add an interface solely for mocking.
- Distinguish internal seams, private to the implementation, from the external interface presented to callers.
- Prefer two justified adapters over a hypothetical seam with only one implementation.
- Do not expose internal test seams as public API.

## Testing strategy: replace, do not layer

- Test behavior through the deepened module's public interface.
- Retire tests of obsolete shallow wrappers only when equivalent behavior coverage exists.
- Assert observable outcomes rather than private state.
- Keep tests stable across internal refactors.
- Do not delete existing tests as part of a design proposal; implementation owners must make and verify any test migration.
