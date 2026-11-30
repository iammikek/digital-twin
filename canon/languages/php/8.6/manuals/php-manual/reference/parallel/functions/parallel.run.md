<!-- Source: PHP Documentation, php/doc-en, reference/parallel/functions/parallel.run.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\run

Execution

# Description

    Future parallel\run(Closure $task)

Shall schedule `task` for execution in parallel.

    Future parallel\run(Closure $task, array $argv)

Shall schedule `task` for execution in parallel, passing `argv` at execution time.

# Automatic Scheduling

If a `\parallel\Runtime` internally created and cached by a previous call to `parallel\run` is idle, it will be used to execute the task. If no `\parallel\Runtime` is idle parallel will create and cache a `\parallel\Runtime`.

> [!NOTE]
> `\parallel\Runtime` objects created by the programmer are not used for automatic scheduling.

# See Also
