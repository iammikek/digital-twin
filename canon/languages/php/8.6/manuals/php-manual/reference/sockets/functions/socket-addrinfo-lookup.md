<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-addrinfo-lookup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_addrinfo_lookup

Get array with contents of getaddrinfo about the given hostname

# Description

    array socket_addrinfo_lookup(string $host, [string $service = null], [array $hints = []])

Lookup different ways we can connect to `host`. The returned array contains a set of `AddressInfo` instances that we can bind to using `socket_addrinfo_bind`.

# Parameters

`host`  
Hostname to search.

`service`  
The service to connect to. If service is a numeric string, it designates the port. Otherwise it designates a network service name, which is mapped to a port by the operating system.

`hints`  
Hints provide criteria for selecting addresses returned. You may specify the hints as defined by getaddrinfo.

# Return Values

Returns an array of `AddressInfo` instances that can be used with the `socket_addrinfo_*` family of functions. On failure, `false` is returned.

# Errors/Exceptions

A ValueError is thrown if `hints` contains an unrecognized string key. As of PHP 8.5.0, a ValueError is also thrown if the array contains an integer key, an unsupported address family, or a value outside the allowed range for the corresponding hint. A TypeError is thrown if a hint value cannot be converted to an integer.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws a TypeError if any value of the `hints` array cannot be cast to int, and may throw a ValueError if any of these values overflow. |
| 8.0.0 | On success, this function returns an array of `AddressInfo` instances now; previously, an array of `resource`s was returned. |
| 8.0.0 | `service` is nullable now. |

# See Also

`socket_addrinfo_bind`, `socket_addrinfo_connect`, `socket_addrinfo_explain`
