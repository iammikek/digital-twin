<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/send.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::send

stomp_send

Sends a message

# Description

(method):

    bool Stomp::send(string $destination, mixed $msg, [array $headers])

:

    bool stomp_send(resource $link, string $destination, mixed $msg, [array $headers])

Sends a message to the Message Broker.

# Parameters

`destination`  
Where to send the message

`msg`  
Message to send.

# Return Values

# Examples

See `stomp_ack`.

# Notes
