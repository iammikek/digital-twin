<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/deletemulti.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::deleteMulti

Delete multiple items

# Description

    array Memcached::deleteMulti(array $keys, [int $time = 0])

Delete the array of `keys` from the server.

# Parameters

`keys`  
The keys to be deleted.

`time`  
The amount of time the server will wait to delete the items.

# Return Values

# See Also

Memcached::delete, Memcached::deleteByKey, Memcached::deleteMultiByKey
