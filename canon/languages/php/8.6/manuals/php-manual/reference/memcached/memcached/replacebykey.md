<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/replacebykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::replaceByKey

Replace the item under an existing key on a specific server

# Description

    bool Memcached::replaceByKey(string $server_key, string $key, mixed $value, [int $expiration = 0])

`Memcached::replaceByKey` is functionally equivalent to Memcached::replace, except that the free-form `server_key` can be used to map the `key` to a specific server. This is useful if you need to keep a bunch of related keys on a certain server.

# Parameters

`server_key`  

`key`  

`value`  

`expiration`  

# Return Values

The Memcached::getResultCode will return `Memcached::RES_NOTSTORED` if the key does not exist.

# See Also

Memcached::replace, Memcached::set, Memcached::add
