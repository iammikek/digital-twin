<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::flush

memcache_flush

Flush all existing items at the server

# Description

    bool Memcache::flush()

    bool memcache_flush(Memcache $memcache)

`Memcache::flush` immediately invalidates all existing items. `Memcache::flush` doesn't actually free any resources, it only marks all the items as expired, so occupied memory will be overwritten by new items.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcache::flush` example

</div>

```
<?php

/* procedural API */
$memcache_obj = memcache_connect('memcache_host', 11211);

memcache_flush($memcache_obj);

/* OO API */

$memcache_obj = new Memcache;
$memcache_obj->connect('memcache_host', 11211);

$memcache_obj->flush();

?>

   
```

</div>
