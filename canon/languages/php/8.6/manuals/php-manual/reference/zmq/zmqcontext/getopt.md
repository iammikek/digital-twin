<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqcontext/getopt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQContext::getOpt

Get context option

# Description

    mixed ZMQContext::getOpt(string $key)

Returns the value of a context option.

# Parameters

`key`  
An integer representing the option. See the `ZMQ::CTXOPT_*` constants.

# Return Values

Returns either a `string` or an `int` depending on `key`. Throws ZMQContextException on error.
