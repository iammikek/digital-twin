<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/replace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::replace

Replace the item under an existing key

# Description

    bool Memcached::replace(string $key, mixed $value, [int $expiration = 0])

`Memcached::replace` is similar to Memcached::set, but the operation fails if the `key` does not exist on the server.

# Parameters

`key`  

`value`  

`expiration`  

# Return Values

The Memcached::getResultCode will return `Memcached::RES_NOTSTORED` if the key does not exist.

# See Also

Memcached::replaceByKey, Memcached::set, Memcached::add
