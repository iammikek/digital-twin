# TypeScript 5 principles

1. **Strict mode on** — Keep `"strict": true` in `tsconfig.json`. Do not weaken it per file to get a build green. Strict turns on `strictNullChecks`, `noImplicitAny`, `strictFunctionTypes`, and the rest of the family.
2. **`unknown` over `any`** — Use `unknown` for untrusted input and narrow it before use. `any` needs a comment saying why it is there and when it goes away.
3. **Narrow with types, not casts** — Prefer type guards, `in` checks, and discriminated unions over `as` assertions. An `as` cast is a claim the reviewer has to check by hand.
4. **`satisfies` for checked literals** — Use `satisfies` when you want the compiler to check a value against a type while keeping its literal type. Use a type annotation when you want the declared type to win.
5. **`import type` for type-only imports** — Keeps runtime output clean and makes intent obvious. Pair with `verbatimModuleSyntax` where the project uses it.
6. **Model states as unions** — Use discriminated unions (`{ kind: "ok", data } | { kind: "error", message }`) instead of bags of optional fields and boolean flags.
7. **Index access is not free** — Consider `noUncheckedIndexedAccess`. Treat `arr[i]` and `record[key]` as possibly `undefined` in new code.
8. **Explicit return types on exported functions** — Inferred return types are fine internally. Exported functions should state their return type so changes to the body cannot silently change the public contract.
9. **Avoid `enum` in new code where a union works** — A string literal union (`"draft" | "published"`) is simpler, has no runtime object, and works better with `satisfies`.
10. **Never ship a type that lies** — If a function can return `undefined`, the type must say so. Non-null assertions (`!`) are the same kind of claim as `as`.
