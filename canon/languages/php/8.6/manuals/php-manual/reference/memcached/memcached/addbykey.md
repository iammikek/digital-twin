<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/addbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::addByKey

Add an item under a new key on a specific server

# Description

    bool Memcached::addByKey(string $server_key, string $key, mixed $value, [int $expiration = 0])

`Memcached::addByKey` is functionally equivalent to Memcached::add, except that the free-form `server_key` can be used to map the `key` to a specific server. This is useful if you need to keep a bunch of related keys on a certain server.

# Parameters

`server_key`  

`key`  

`value`  

`expiration`  

# Return Values

The Memcached::getResultCode will return `Memcached::RES_NOTSTORED` if the key already exists.

# See Also

Memcached::add, Memcached::set, Memcached::replace
