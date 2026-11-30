<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/incrementbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::incrementByKey

Increment numeric item's value, stored on a specific server

# Description

    int Memcached::incrementByKey(string $server_key, string $key, [int $offset = 1], [int $initial_value = 0], [int $expiry = 0])

`Memcached::incrementByKey` increments a numeric item's value by the specified `offset`. If the item's value is not numeric, an error will result. `Memcached::incrementByKey` will set the item to the `initial_value` parameter if the key doesn't exist.

# Parameters

`server_key`  

`key`  
The key of the item to increment.

`offset`  
The amount by which to increment the item's value.

`initial_value`  
The value to set the item to if it doesn't currently exist.

`expiry`  
The expiry time to set on the item.

# Return Values

Returns new item's value on success.

# See Also

Memcached::decrement, Memcached::decrementByKey, Memcached::increment
