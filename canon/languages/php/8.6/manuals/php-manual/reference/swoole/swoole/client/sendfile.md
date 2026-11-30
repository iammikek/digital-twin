<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/client/sendfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Client::sendfile

Send file to the remote TCP socket.

# Description

    bool Swoole\Client::sendfile(string $filename, [int $offset])

This is a wrapper of the Linux sendfile system call.

# Parameters

`filename`  
File path of the file to send.

`offset`  
Offset of the file to send

# Return Values
