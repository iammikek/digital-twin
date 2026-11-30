# Exemplar: review note on derived state

`fullName` is stored in state and updated in a `useEffect` whenever `firstName` or `lastName` changes. That adds a render where `fullName` is stale and another render to fix it. Compute `const fullName = firstName + ' ' + lastName;` during render and delete the state and the Effect.
