<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/deletebykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::deleteByKey

Delete an item from a specific server

# Description

    bool Memcached::deleteByKey(string $server_key, string $key, [int $time = 0])

`Memcached::deleteByKey` is functionally equivalent to Memcached::delete, except that the free-form `server_key` can be used to map the `key` to a specific server.

# Parameters

`server_key`  

`key`  
The key to be deleted.

`time`  
The amount of time the server will wait to delete the item.

# Return Values

The Memcached::getResultCode will return `Memcached::RES_NOTFOUND` if the key does not exist.

# See Also

Memcached::delete, Memcached::deleteMulti, Memcached::deleteMultiByKey
