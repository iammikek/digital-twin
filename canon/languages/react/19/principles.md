# React 19 principles

1. **Components are pure** — Given the same props and state, render the same JSX. Do not mutate props, variables outside the component, or objects you did not create during render.
2. **Derive, don't sync** — If a value can be computed from props or state, compute it during render. Do not store it in state and sync it with an Effect.
3. **Effects are for synchronising with the outside world** — Use them for network calls, subscriptions, timers, and DOM APIs. Do not use them to respond to user events; put that logic in the event handler.
4. **State is a snapshot** — A `setState` call does not change the variable in the current render. Read the new value in the next render, or use an updater function when the next value depends on the previous one.
5. **Update objects and arrays immutably** — Copy before changing. Mutating state will not re-render and makes bugs hard to see.
6. **Lift state to the nearest shared parent** — Two siblings that need the same value share it through their parent, not through a global variable or an Effect that copies values between them.
7. **Keys identify list items** — Give each item in a list a stable key that comes from the data, not the array index, when items can be reordered, added, or removed.
8. **Reducers for complex state transitions** — When many state updates depend on each other or on named actions, a reducer makes the transitions explicit.
9. **Refs hold values that do not affect rendering** — Use refs for DOM nodes, timers, and mutable values that should not trigger a re-render. Do not read or write `ref.current` during render.
10. **Custom hooks share stateful logic, not JSX** — Name them `useSomething` and keep the same rules as built-in hooks: call them at the top level of a component or another hook.
11. **Avoid unnecessary Effects** — Before adding an Effect, check whether the work belongs in render, in an event handler, or in a data library. The "You Might Not Need an Effect" guide covers the common cases.
