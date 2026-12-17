# Good and Bad Tests

Tests should specify externally observable behavior at an agreed public seam. The examples below are illustrative; adapt syntax to the repository's actual language and test framework rather than assuming a particular runner.

## Good tests

**Public-interface behavior:** exercise a real caller-facing operation and assert the outcome that matters.

```typescript
test("a valid cart can be checked out", async () => {
  const cart = createCart();
  cart.add(product);

  const result = await checkout(cart, paymentMethod);

  expect(result.status).toBe("confirmed");
});
```

Why this is useful:
- It describes behavior a caller relies on.
- It uses the public interface.
- It can survive internal refactoring.
- It describes what happens, not which private method was called.

**Independent expected value:** expectations must come from a source independent of the implementation.

```typescript
test("calculates the total for two line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```

The literal expected value is independently checkable.

## Bad tests

**Implementation-detail test:** asserting a private collaborator call makes internal structure part of the contract.

```typescript
test("checkout calls an internal payment service method", async () => {
  const payment = mockInternalPaymentService();
  await checkout(cart, paymentMethod);
  expect(payment.process).toHaveBeenCalledWith(cart.total);
});
```

Red flags:
- Mocking collaborators owned by the same module/system.
- Testing private methods.
- Asserting internal call counts or order without a public contract requiring it.
- Tests failing after harmless refactoring while behavior is unchanged.

**Side-channel verification:** bypassing the public interface to inspect internal persistence can couple the test to storage details.

```typescript
// Avoid querying private storage directly to prove a caller-visible result.
await createUser({ name: "Alice" });
const row = await internalDatabase.query("SELECT * FROM users");
expect(row).toBeDefined();
```

Prefer verifying the result through a public retrieval operation when that is the agreed seam:

```typescript
const user = await createUser({ name: "Alice" });
const retrieved = await getUser(user.id);
expect(retrieved.name).toBe("Alice");
```

**Tautological test:** deriving expected output by repeating the implementation's algorithm makes the assertion agree by construction.

```typescript
// Avoid: expected repeats the same summing algorithm.
const expected = items.reduce((sum, item) => sum + item.price, 0);
expect(calculateTotal(items)).toBe(expected);
```

Use a worked example, specification, contract, or known-good literal instead.

## Review checklist

Before accepting a test, ask:
- Does it exercise a user-visible or caller-visible behavior?
- Is its seam public and explicitly confirmed?
- Would it survive a refactor that preserves behavior?
- Is the expected result independent of the implementation?
- Does it avoid mocking internal collaborators?
- Does its fixture represent behavior the real dependency can produce?
- Does it cover one focused behavior rather than speculative future scope?

Do not treat a passing test as proof of behavior outside the seam it actually exercises.
