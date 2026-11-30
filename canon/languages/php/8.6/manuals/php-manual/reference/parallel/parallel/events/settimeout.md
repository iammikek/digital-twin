<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/events/settimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Events::setTimeout

Behaviour

# Description

By default when events are polled for, blocking will occur (at the PHP level) until the first event can be returned: Setting the timeout causes an exception to be thrown when the timeout is reached.

This differs from setting blocking mode to `false` with parallel\Events::setBlocking, which will not cause an exception to be thrown.

    void parallel\Events::setTimeout(int $timeout)

Shall set the timeout in microseconds

# Exceptions

> [!WARNING]
> Shall throw `parallel\Events\Error` if loop is non-blocking.
