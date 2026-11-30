<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/unsubscribe.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::unsubscribe

stomp_unsubscribe

Removes an existing subscription

# Description

(method):

    bool Stomp::unsubscribe(string $destination, [array $headers])

:

    bool stomp_unsubscribe(resource $link, string $destination, [array $headers])

Removes an existing subscription.

# Parameters

`destination`  
Subscription to remove.

# Return Values

# Examples

See `stomp_ack`.

# Notes
