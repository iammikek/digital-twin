<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/client/sendto.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Client::sendto

Send data to the remote UDP address.

# Description

    bool Swoole\Client::sendto(string $ip, int $port, string $data)

The swoole client should be type of SWOOLE_SOCK_UDP or SWOOLE_SOCK_UDP6.

# Parameters

`ip`  
The IP address of remote host, IPv4 or IPv6.

`port`  
The port number of remote host.

`data`  
The data to send which should be less-than 64K.

# Return Values
