<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/decrementbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::decrementByKey

Decrement numeric item's value, stored on a specific server

# Description

    int Memcached::decrementByKey(string $server_key, string $key, [int $offset = 1], [int $initial_value = 0], [int $expiry = 0])

`Memcached::decrementByKey` decrements a numeric item's value by the specified `offset`. If the item's value is not numeric, an error will result. If the operation would decrease the value below 0, the new value will be 0. `Memcached::decrementByKey` will set the item to the `initial_value` parameter if the key doesn't exist.

# Parameters

`server_key`  

`key`  
The key of the item to decrement.

`offset`  
The amount by which to decrement the item's value.

`initial_value`  
The value to set the item to if it doesn't currently exist.

`expiry`  
The expiry time to set on the item.

# Return Values

Returns item's new value on success.

# See Also

Memcached::decrement, Memcached::increment, Memcached::incrementByKey
