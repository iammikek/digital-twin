<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/deletemultibykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::deleteMultiByKey

Delete multiple items from a specific server

# Description

    array Memcached::deleteMultiByKey(string $server_key, array $keys, [int $time = 0])

`Memcached::deleteMultiByKey` is functionally equivalent to Memcached::deleteMulti, except that the free-form `server_key` can be used to map the `keys` to a specific server.

# Parameters

`server_key`  

`keys`  
The keys to be deleted.

`time`  
The amount of time the server will wait to delete the items.

# Return Values

# See Also

Memcached::delete, Memcached::deleteByKey, Memcached::deleteMulti
