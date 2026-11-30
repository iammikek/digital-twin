<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/subscribe.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::subscribe

stomp_subscribe

Registers to listen to a given destination

# Description

(method):

    bool Stomp::subscribe(string $destination, [array $headers])

:

    bool stomp_subscribe(resource $link, string $destination, [array $headers])

Registers to listen to a given destination.

# Parameters

`destination`  
Destination to subscribe to.

# Return Values

# Examples

See `stomp_ack`.

# Notes
