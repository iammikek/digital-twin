<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/appendbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::appendByKey

Append data to an existing item on a specific server

# Description

    bool Memcached::appendByKey(string $server_key, string $key, string $value)

`Memcached::appendByKey` is functionally equivalent to Memcached::append, except that the free-form `server_key` can be used to map the `key` to a specific server.

# Parameters

`server_key`  

`key`  

`value`  
The string to append.

# Return Values

Returns `null` when compression is on.

# Errors/Exceptions

Returns `null` and raises an `E_WARNING` when compression is enabled.

# See Also

Memcached::append, Memcached::prepend
