<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqsocket/bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQSocket::bind

Bind the socket

# Description

    ZMQSocket ZMQSocket::bind(string $dsn, [bool $force = false])

Bind the socket to an endpoint. The endpoint is defined in format `transport://address` where transport is one of the following: inproc, ipc, tcp, pgm or epgm.

# Parameters

`dsn`  
The bind dsn, for example `transport://address`.

`force`  
Tries to bind even if the socket has already been bound to the given endpoint.

# Return Values

Returns the current object. Throws ZMQSocketException on error.
