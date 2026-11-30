<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getdelayedbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getDelayedByKey

Request multiple items from a specific server

# Description

    bool Memcached::getDelayedByKey(string $server_key, array $keys, [bool $with_cas = false], [callable $value_cb = null])

`Memcached::getDelayedByKey` is functionally equivalent to Memcached::getDelayed, except that the free-form `server_key` can be used to map the `keys` to a specific server.

# Parameters

`server_key`  

`keys`  
Array of keys to request.

`with_cas`  
Whether to request CAS token values also.

`value_cb`  
The result callback or `null`.

# Return Values

# See Also

Memcached::getDelayed, Memcached::fetch, Memcached::fetchAll
