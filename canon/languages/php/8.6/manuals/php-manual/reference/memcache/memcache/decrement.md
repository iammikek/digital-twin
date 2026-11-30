<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/decrement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::decrement

memcache_decrement

Decrement item's value

# Description

    int Memcache::decrement(string $key, [int $value = 1])

    int memcache_decrement(Memcache $memcache, string $key, [int $value = 1])

`Memcache::decrement` decrements value of the item by `value`. Similarly to `Memcache::increment`, current value of the item is being converted to numerical and after that `value` is subtracted.

> [!NOTE]
> New item's value will not be less than zero.

> [!NOTE]
> Do not use `Memcache::decrement` with item, which was stored compressed, because consequent call to `Memcache::get` will fail.

`Memcache::decrement` *does not* create an item if it didn't exist.

# Parameters

`key`  
Key of the item do decrement.

`value`  
Decrement the item by `value`.

# Return Values

Returns item's new value on success.

# Examples

<div class="example">

<div class="title">

`Memcache::decrement` example

</div>

```
<?php

/* procedural API */
$memcache_obj = memcache_connect('memcache_host', 11211);
/* decrement item by 2 */
$new_value = memcache_decrement($memcache_obj, 'test_item', 2);

/* OO API */
$memcache_obj = new Memcache;
$memcache_obj->connect('memcache_host', 11211);
/* decrement item by 3 */
$new_value = $memcache_obj->decrement('test_item', 3);
?>

    
```

</div>

# See Also

Memcache::increment

Memcache::replace
