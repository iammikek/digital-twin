<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/events/setblocking.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Events::setBlocking

Behaviour

# Description

By default when events are polled for, blocking will occur (at the PHP level) until the first event can be returned: Setting blocking mode to `false` will cause poll to return control if the first target polled is not ready.

This differs from setting a timeout of 0 with parallel\Events::setTimeout, since a timeout of 0, while allowed, will cause an exception to be raised, which may be extremely slow or wasteful if what is really desired is non-blocking behaviour.

A non-blocking loop effects the return value of parallel\Events::poll, such that it may be `null` before all events have been processed.

    void parallel\Events::setBlocking(bool $blocking)

Shall set blocking mode

# Exceptions

> [!WARNING]
> Shall throw `parallel\Events\Error` if loop has timeout set.
