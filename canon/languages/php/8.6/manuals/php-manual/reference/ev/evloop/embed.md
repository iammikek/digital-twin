<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/embed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::embed

Creates an instance of EvEmbed watcher associated with the current EvLoop object

# Description

    EvEmbed EvLoop::embed(string $other, [string $callback], [string $data], [string $priority])

Creates an instance of `EvEmbed` watcher associated with the current `EvLoop` object.

# Parameters

All parameters have the same meaning as for EvEmbed::\_\_construct.

# Return Values

Returns EvEmbed object on success.

# See Also

EvEmbed::\_\_construct
