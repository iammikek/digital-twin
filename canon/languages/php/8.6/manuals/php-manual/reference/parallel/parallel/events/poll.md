<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/events/poll.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Events::poll

Polling

# Description

    parallel\Events\Event parallel\Events::poll()

Shall poll for the next event

# Return Values

Should there be no targets remaining, `null` shall be returned

Should this be a non-blocking loop, and blocking would occur, `null` shall be returned

Otherwise, the `parallel\Events\Event` returned describes the event.

# Exceptions

> [!WARNING]
> Shall throw `parallel\Events\Error\Timeout` if timeout is used and reached.
