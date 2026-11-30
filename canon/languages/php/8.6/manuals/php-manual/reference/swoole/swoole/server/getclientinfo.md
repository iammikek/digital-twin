<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/server/getclientinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Server::getClientInfo

Get the connection info by file description.

# Description

    array Swoole\Server::getClientInfo(int $fd, [int $reactor_id], [bool $ignore_error])

# Parameters

`fd`  
File descriptors.

`reactor_id`  
The Reactor thread ID where the connection is made.

`ignore_error`  
Whether to ignore errors, if set to true, connection information will be returned even if the connection is closed.

# Return Values

Returns information about the client connection.
