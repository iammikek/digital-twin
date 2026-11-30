<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqsocket/recvmulti.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQSocket::recvMulti

Receives a multipart message

# Description

    array ZMQSocket::recvMulti([int $mode = 0])

Receive an array multipart message from a socket. By default receiving will block until a message is available unless `ZMQ::MODE_NOBLOCK` flag is used.

# Parameters

`mode`  
Pass mode flags to receive multipart messages or non-blocking operation. See `ZMQ::MODE_*` constants.

# Return Values

Returns the array of message parts. Throws ZMQSocketException in error. If `ZMQ::MODE_NOBLOCK` is used and the operation would block `bool` false shall be returned.
