<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getmultibykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getMultiByKey

Retrieve multiple items from a specific server

# Description

    array Memcached::getMultiByKey(string $server_key, array $keys, [int $get_flags = 0])

`Memcached::getMultiByKey` is functionally equivalent to Memcached::getMulti, except that the free-form `server_key` can be used to map the `keys` to a specific server.

# Parameters

`server_key`  

`keys`  
Array of keys to retrieve.

`get_flags`  
The flags for the get operation.

# Return Values

Returns the array of found items.

# Changelog

| Version | Description |
|----|----|
| PECL memcached 3.0.0 | The `cas_tokens` parameter was removed. The `Memcached::GET_EXTENDED` was added and when passed as a flag it ensures the CAS tokens to be fetched. |

# See Also

Memcached::getMulti, Memcached::get, Memcached::getDelayed
