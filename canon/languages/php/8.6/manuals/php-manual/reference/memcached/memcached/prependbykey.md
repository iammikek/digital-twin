<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/prependbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::prependByKey

Prepend data to an existing item on a specific server

# Description

    bool Memcached::prependByKey(string $server_key, string $key, string $value)

`Memcached::prependByKey` is functionally equivalent to Memcached::prepend, except that the free-form `server_key` can be used to map the `key` to a specific server.

# Parameters

`server_key`  

`key`  
The key of the item to prepend the data to.

`value`  
The string to prepend.

# Return Values

Returns `null` when compression is on.

# Errors/Exceptions

Returns `null` and raises an `E_WARNING` when compression is enabled.

# See Also

Memcached::prepend, Memcached::append
