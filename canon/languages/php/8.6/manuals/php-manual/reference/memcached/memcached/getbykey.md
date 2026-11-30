<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getByKey

Retrieve an item from a specific server

# Description

    mixed Memcached::getByKey(string $server_key, string $key, [callable $cache_cb = null], [int $get_flags = 0])

`Memcached::getByKey` is functionally equivalent to Memcached::get, except that the free-form `server_key` can be used to map the `key` to a specific server.

# Parameters

`server_key`  

`key`  
The key of the item to fetch.

`cache_cb`  
Read-through caching callback or `null`

`get_flags`  
Flags to control the returned result. When value of `Memcached::GET_EXTENDED` is given will return the CAS token.

# Return Values

Returns the value stored in the cache or `false` otherwise. The Memcached::getResultCode will return `Memcached::RES_NOTFOUND` if the key does not exist.

# Changelog

| Version | Description |
|----|----|
| PECL memcached 3.0.0 | The `cas_token` parameter was removed. Instead `get_flags` was added and when it is given the value of `Memcached::GET_EXTENDED` it will ensure the CAS token to be fetched. |

# See Also

Memcached::get, Memcached::getMulti, Memcached::getDelayed
