<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-addrinfo-connect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_addrinfo_connect

Create and connect to a socket from a given addrinfo

# Description

    Socket socket_addrinfo_connect(AddressInfo $address)

Create a `Socket` instance, and connect it to the provided `AddressInfo` instance. The return value of this function may be used with the rest of the socket functions.

# Parameters

`address`  
`AddressInfo` instance created from `socket_addrinfo_lookup`.

# Return Values

Returns a `Socket` instance on success or `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `Socket` instance now; previously, a `resource` was returned. |

# See Also

`socket_addrinfo_bind`, `socket_addrinfo_explain`, `socket_addrinfo_lookup`
