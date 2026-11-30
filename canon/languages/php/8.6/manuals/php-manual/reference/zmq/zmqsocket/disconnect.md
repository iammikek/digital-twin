<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqsocket/disconnect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQSocket::disconnect

Disconnect a socket

# Description

    ZMQSocket ZMQSocket::disconnect(string $dsn)

Disconnect the socket from a previously connected remote endpoint. The endpoint is defined in format `transport://address` where transport is one of the following: inproc, ipc, tcp, pgm or epgm.

# Parameters

`dsn`  
The connect dsn, for example `transport://address`.

# Return Values

Returns the current object. Throws ZMQSocketException on error.
