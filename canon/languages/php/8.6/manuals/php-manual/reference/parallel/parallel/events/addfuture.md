<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/events/addfuture.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Events::addFuture

Targets

# Description

    void parallel\Events::addFuture(string $name, parallel\Future $future)

Shall watch for events on the given `future`

# Exceptions

> [!WARNING]
> Shall throw `parallel\Events\Error\Existence` if target with the given name was already added.
