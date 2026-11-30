<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/runtime/kill.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Runtime::kill

Runtime Join

# Description

    void parallel\Runtime::kill()

Shall attempt to force the runtime to shutdown.

> [!NOTE]
> Tasks scheduled for execution will not be executed, the currently running task shall be interrupted.

> [!WARNING]
> Internal function calls in progress cannot be interrupted.

# Exceptions

> [!WARNING]
> Shall throw `parallel\Runtime\Error\Closed` if `Runtime` was closed.
