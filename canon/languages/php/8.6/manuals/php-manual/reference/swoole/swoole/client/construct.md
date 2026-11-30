<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/client/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Client::\_\_construct

Create Swoole sync or async TCP/UDP client, with or without SSL.

# Description

public

Swoole\Client::\_\_construct

int

sock_type

int

is_async

# Parameters

`sock_type`  
The type of socket: SWOOLE_TCP, SWOOLE_UDP, SWOOLE_ASYNC, SWOOLE_SSL, SWOOLE_KEEP.

`is_async`  
Synchronous or asynchronous client.
