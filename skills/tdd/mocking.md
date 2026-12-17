# Mocking Guidelines

Mock only at genuine system boundaries, and only when doing so preserves the contract that callers observe.

## Appropriate boundaries

Potential boundaries include:
- External services such as payment, email, or third-party APIs.
- Databases when a real test database is impractical; prefer a representative test database when feasible.
- Time and randomness when deterministic behavior is required.
- File systems or other operating-system resources when isolation is necessary.

These are examples, not assumptions that a particular tool or service exists in the project.

## Avoid mocking

Do not mock:
- Classes or modules within the unit under test.
- Internal collaborators whose behavior is part of the real execution path.
- Dependencies controlled by the same codebase merely to make the test easier.
- A public interface in a way that bypasses the behavior the test claims to verify.

Over-mocking creates tests that describe the mock setup rather than the product behavior.

## Designing boundary interfaces

When implementation is authorized and the approved task requires a boundary seam, prefer explicit dependency injection over constructing external clients deep inside business logic.

```typescript
// Boundary dependency is explicit and can be replaced in a focused test.
function processPayment(order, paymentClient) {
  return paymentClient.charge(order.total);
}
```

Avoid hiding construction and credentials inside the operation:

```typescript
// Harder to isolate; do not expose credentials in tests or examples.
function processPayment(order) {
  const client = new PaymentClient(readSecretFromEnvironment());
  return client.charge(order.total);
}
```

Do not introduce an abstraction solely to make mocking convenient. First establish that a real, approved public seam is needed.

## Prefer specific boundary operations

A narrow SDK-style interface is often easier to reason about than a generic fetcher with conditional behavior.

```typescript
const api = {
  getUser: (id) => fetchUser(id),
  getOrders: (userId) => fetchOrders(userId),
  createOrder: (data) => submitOrder(data),
};
```

Each operation can have a specific contract and representative fixture. The exact interface should follow existing project patterns, not be imposed without repository evidence.

## Prevent mock drift

Ground mock behavior in an independent source of truth:
- Published dependency documentation or types.
- A recorded, sanitized response from the real boundary.
- A contract test or verified schema.
- A representative fixture whose provenance is understood.

Avoid arbitrary mock responses, impossible error shapes, or conditional mock logic that silently diverges from production behavior. Redact all secrets and sensitive data from captured fixtures.

A mock proves only the behavior represented by its contract. It does not prove the real external service is available or behaves identically in every environment.
