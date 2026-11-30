<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqcontext/setopt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQContext::setOpt

Set a socket option

# Description

    ZMQContext ZMQContext::setOpt(int $key, mixed $value)

Sets a ZMQ context option. The type of the `value` depends on the `key`. See [ZMQ Constant Types](#zmq.constants) for more information.

# Parameters

`key`  
One of the `ZMQ::CTXOPT_*` constants.

`value`  
The value of the parameter.

# Return Values

Returns the current object. Throws ZMQContextException on error.
