<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::add

Add an item under a new key

# Description

    bool Memcached::add(string $key, mixed $value, [int $expiration = 0])

`Memcached::add` is similar to Memcached::set, but the operation fails if the `key` already exists on the server.

# Parameters

`key`  

`value`  

`expiration`  

# Return Values

The Memcached::getResultCode will return `Memcached::RES_NOTSTORED` if the key already exists.

# See Also

Memcached::addByKey, Memcached::set, Memcached::replace
