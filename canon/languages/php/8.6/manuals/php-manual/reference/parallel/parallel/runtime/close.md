<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/runtime/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Runtime::close

Runtime Graceful Join

# Description

    void parallel\Runtime::close()

Shall request that the runtime shutsdown.

> [!NOTE]
> Tasks scheduled for execution will be executed before the shutdown occurs.

# Exceptions

> [!WARNING]
> Shall throw `parallel\Runtime\Error\Closed` if `Runtime` was already closed.
