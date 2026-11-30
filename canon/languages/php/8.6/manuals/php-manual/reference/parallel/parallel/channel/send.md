<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/channel/send.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Channel::send

Sharing

# Description

    void parallel\Channel::send(mixed $value)

Shall send the given value on this channel

# Exceptions

> [!WARNING]
> Shall throw `parallel\Channel\Error\Closed` if channel is closed.

> [!WARNING]
> Shall throw `parallel\Channel\Error\IllegalValue` if value is illegal.
