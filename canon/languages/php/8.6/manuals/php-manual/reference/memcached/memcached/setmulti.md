<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setmulti.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setMulti

Store multiple items

# Description

    bool Memcached::setMulti(array $items, [int $expiration = 0])

`Memcached::setMulti` is similar to Memcached::set, but instead of a single key/value item, it works on multiple items specified in `items`. The `expiration` time applies to all the items at once.

# Parameters

`items`  

`expiration`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcached::setMulti` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$items = array(
    'key1' => 'value1',
    'key2' => 'value2',
    'key3' => 'value3'
);
$m->setMulti($items, time() + 300);
?>

    
```

</div>

# See Also

Memcached::setMultiByKey, Memcached::set
