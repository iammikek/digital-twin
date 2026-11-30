<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqsocket/getsockopt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQSocket::getSockOpt

Get socket option

# Description

    mixed ZMQSocket::getSockOpt(string $key)

Returns the value of a socket option.

# Parameters

`key`  
An integer representing the option. See the `ZMQ::SOCKOPT_*` constants.

# Return Values

Returns either a `string` or an `int` depending on `key`. Throws ZMQSocketException on error.
