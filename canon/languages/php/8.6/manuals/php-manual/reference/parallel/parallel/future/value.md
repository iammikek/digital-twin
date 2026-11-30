<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/future/value.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Future::value

Resolution

# Description

    mixed parallel\Future::value()

Shall return (and if necessary wait for) return from task

# Exceptions

> [!WARNING]
> Shall throw `parallel\Future\Error` if waiting failed (internal error).

> [!WARNING]
> Shall throw `parallel\Future\Error\Killed` if `parallel\Runtime` executing task was killed.

> [!WARNING]
> Shall throw `parallel\Future\Error\Cancelled` if task was cancelled.

> [!WARNING]
> Shall throw `parallel\Future\Error\Foreign` if task raised an unrecognized uncaught exception.

> [!WARNING]
> Shall rethrow `Throwable` uncaught in task
