# Playbook: first-pass review of TypeScript 5 code

1. Confirm `tsconfig.json` has `strict: true` and nothing in the diff turns it off, including per-file `// @ts-nocheck` or `// @ts-ignore`.
2. Search the diff for `any`, `as`, and `!`. For each one, ask for a narrowing guard, or a comment that says why the cast is safe.
3. Check external input (HTTP bodies, `JSON.parse`, environment variables, message queues) is typed `unknown` and validated into a real type before use.
4. Look for boolean-flag combinations and optional-field bags that should be discriminated unions.
5. Check type-only imports use `import type` where the project expects it.
6. Confirm exported functions have explicit return types.
7. Look for `enum` additions. Ask whether a string literal union would do.
8. Run `tsc --noEmit` (or the project's typecheck script) and check the diff does not add new suppressions to make it pass.
