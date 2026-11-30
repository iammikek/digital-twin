<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/async/dnslookup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Async::dnsLookup

Async and non-blocking hostname to IP lookup.

# Description

    void Swoole\Async::dnsLookup(string $hostname, callable $callback)

# Parameters

`hostname`  
The host name.

`callback`  
    mixed callback(string $hostname, string $ip)

`hostname`  
The host name.

`IP`  
The IP address.
