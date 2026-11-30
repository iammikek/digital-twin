<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqpoll/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQPoll::add

Add item to the poll set

# Description

    string ZMQPoll::add(mixed $entry, int $type)

Adds a new item to the poll set and returns the internal id of the added item. The item can be removed from the poll set using the returned string id.

# Parameters

`entry`  
ZMQSocket object or a PHP stream resource

`type`  
Defines what activity the socket is polled for. See `ZMQ::POLL_IN` and `ZMQ::POLL_OUT` constants.

# Return Values

Returns a string id of the added item which can be later used to remove the item. Throws ZMQPollException on error.
