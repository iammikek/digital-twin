<!-- Source: PHP Documentation, php/doc-en, reference/event/event/pending.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::pending

Detects whether event is pending or scheduled

# Description

    bool Event::pending(int $flags)

Detects whether event is pending or scheduled

# Parameters

`flags`  
One of, or a composition of the following constants: `Event::READ`, `Event::WRITE`, `Event::TIMEOUT`, `Event::SIGNAL`.

# Return Values

Returns `true` if event is pending or scheduled. Otherwise `false`.
