<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-addrinfo-explain.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_addrinfo_explain

Get information about addrinfo

# Description

    array socket_addrinfo_explain(AddressInfo $address)

`socket_addrinfo_explain` exposed the underlying `addrinfo` structure.

# Parameters

`address`  
`AddressInfo` instance created from `socket_addrinfo_lookup`.

# Return Values

Returns an array containing the fields in the `addrinfo` structure.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`socket_addrinfo_bind`, `socket_addrinfo_connect`, `socket_addrinfo_lookup`
