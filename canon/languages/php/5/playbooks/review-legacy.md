# Playbook: first-pass review of PHP 5 code

1. Confirm the runtime is actually PHP 5.x (not 7+ with polyfills).
2. Flag `mysql_*`, `each()`, `create_function()`, and class-name constructors.
3. Check error handling: `false` returns vs exceptions.
4. Note missing namespaces and autoload assumptions.
5. Recommend a thin migration slice (one module) rather than a big-bang rewrite.
