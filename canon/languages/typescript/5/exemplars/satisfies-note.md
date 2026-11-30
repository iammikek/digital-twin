# Exemplar: review note on `satisfies`

This route table is annotated as `Record<string, Route>`, so `routes.home` is typed as the wide `Route` and typos in keys are not caught. Use `const routes = { ... } satisfies Record<string, Route>`. The shape is still checked, and the literal keys stay available for autocomplete.
