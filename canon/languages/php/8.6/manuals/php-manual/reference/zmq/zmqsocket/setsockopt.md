<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqsocket/setsockopt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQSocket::setSockOpt

Set a socket option

# Description

    ZMQSocket ZMQSocket::setSockOpt(int $key, mixed $value)

Sets a ZMQ socket option. The type of the `value` depends on the `key`. See [ZMQ Constant Types](#zmq.constants) for more information.

# Parameters

`key`  
One of the `ZMQ::SOCKOPT_*` constants.

`value`  
The value of the parameter.

# Return Values

Returns the current object. Throws ZMQSocketException on error.
