<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/events/addchannel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Events::addChannel

Targets

# Description

    void parallel\Events::addChannel(parallel\Channel $channel)

Shall watch for events on the given `channel`

# Exceptions

> [!WARNING]
> Shall throw `parallel\Events\Error\Existence` if channel was already added.
