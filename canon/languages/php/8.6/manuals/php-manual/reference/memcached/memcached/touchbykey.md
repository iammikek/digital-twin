<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/touchbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::touchByKey

Set a new expiration on an item on a specific server

# Description

    bool Memcached::touchByKey(string $server_key, string $key, [int $expiration = 0])

`Memcached::touchByKey` is functionally equivalent to Memcached::touch, except that the free-form `server_key` can be used to map the `key` to a specific server.

# Parameters

`server_key`  

`key`  

`expiration`  

# Return Values

# See Also

Memcached::touch
