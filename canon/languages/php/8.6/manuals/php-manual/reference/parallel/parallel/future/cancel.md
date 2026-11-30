<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/future/cancel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Future::cancel

Cancellation

# Description

    bool parallel\Future::cancel()

Shall try to cancel the task

> [!NOTE]
> If task is running, it will be interrupted.

> [!WARNING]
> Internal function calls in progress cannot be interrupted.

# Exceptions

> [!WARNING]
> Shall throw `parallel\Future\Error\Killed` if `parallel\Runtime` executing task was killed.

> [!WARNING]
> Shall throw `parallel\Future\Error\Cancelled` if task was already cancelled.
