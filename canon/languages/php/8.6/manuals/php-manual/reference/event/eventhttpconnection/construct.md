<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttpconnection/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpConnection::\_\_construct

Constructs EventHttpConnection object

# Description

    EventHttpConnection::__construct(EventBase $base, EventDnsBase $dns_base, string $address, int $port, [EventSslContext $ctx = null])

Constructs EventHttpConnection object.

# Parameters

`base`  
Associated event base.

`dns_base`  
If `dns_base` is `null`, hostname resolution will block.

`address`  
The address to connect to.

`port`  
The port to connect to.

`ctx`  
`EventSslContext` class object. Enables OpenSSL.

> [!NOTE]
> This parameter is available only if `Event` is compiled with OpenSSL support and only with `Libevent 2.1.0-alpha` and higher.

# Changelog

| Version          | Description                    |
|------------------|--------------------------------|
| PECL event 1.9.0 | OpenSSL support (`ctx`) added. |
