<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/iteration.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::iteration

Return the number of times the default event loop has polled for new events

# Description

    int Ev::iteration()

Return the number of times the event loop has polled for new events. Sometimes useful as a generation counter.

# Parameters

# Return Values

Returns number of polls of the default event loop.

# See Also

Ev::depth
