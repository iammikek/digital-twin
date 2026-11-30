<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-forward-accept.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_forward_accept

Accept a connection created by a listener

# Description

    resource ssh2_forward_accept(resource $listener)

Accepts a connection created by a listener.

# Parameters

`desc`  
An SSH2 Listener resource, obtained from a call to `ssh2_forward_listen`.

# Return Values

Returns a stream resource, .
