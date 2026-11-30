# Playbook: first-pass review of React 19 code

1. Check components do not mutate props, state, or module-level variables during render.
2. Look for `useEffect` that only sets state from props or other state. Ask whether the value can be derived in render instead.
3. Look for `useEffect` that responds to a user action. Ask whether that logic belongs in the event handler.
4. Check state updates are immutable (no `push`, `splice`, or direct property writes on state objects).
5. Check list keys come from data and are stable, not array indexes for reorderable lists.
6. Check `ref.current` is not read or written during render.
7. Check Effects that subscribe or fetch return a cleanup function, and that the dependency array is complete.
8. Check that state which can be derived is not duplicated in two places that can drift apart.
