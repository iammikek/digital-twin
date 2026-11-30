<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setmultibykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setMultiByKey

Store multiple items on a specific server

# Description

    bool Memcached::setMultiByKey(string $server_key, array $items, [int $expiration = 0])

`Memcached::setMultiByKey` is functionally equivalent to Memcached::setMulti, except that the free-form `server_key` can be used to map the keys from `items` to a specific server. This is useful if you need to keep a bunch of related keys on a certain server.

# Parameters

`server_key`  

`items`  

`expiration`  

# Return Values

# See Also

Memcached::setMulti, Memcached::set
