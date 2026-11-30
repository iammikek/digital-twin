<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqsocket/unbind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQSocket::unbind

Unbind the socket

# Description

    ZMQSocket ZMQSocket::unbind(string $dsn)

Unbind the socket from an endpoint. The endpoint is defined in format `transport://address` where transport is one of the following: inproc, ipc, tcp, pgm or epgm.

# Parameters

`dsn`  
The previously bound dsn, for example `transport://address`.

# Return Values

Returns the current object. Throws ZMQSocketException on error.
