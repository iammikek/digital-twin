# Pack: TypeScript 5

Language pack for **TypeScript 5.x** code: strict mode, modern module syntax, and the compiler options most teams turn on for application and library code.

Use this pack for code written against TypeScript 5. Do not fall back to pre-4.9 idioms (loose `any` escape hatches, `tslint`-era style, `as`-driven typing) unless you are comparing versions or migrating.

## Covers

- `tsconfig.json` strictness and the flags that go with it
- Typing untrusted input (HTTP, `JSON.parse`, environment variables)
- Narrowing, type guards, and discriminated unions
- Generics, `satisfies`, and `const` type parameters
- Type-only imports and module hygiene
- What to check in a first-pass review

## Does not cover

- Framework-specific typing (React, Node, Express, Nest) beyond general rules
- Build tool configuration (bundlers, transpilers) except where it changes type checking
