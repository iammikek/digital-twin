<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqpoll/getlasterrors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQPoll::getLastErrors

Get poll errors

# Description

    array ZMQPoll::getLastErrors()

Returns the ids of the objects that had errors in the last poll.

# Parameters

# Return Values

Returns an array containing ids for the items that had errors in the last poll. Empty array is returned if there were no errors.
