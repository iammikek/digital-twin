<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/setcompressthreshold.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::setCompressThreshold

memcache_set_compress_threshold

Enable automatic compression of large values

# Description

    bool Memcache::setCompressThreshold(int $threshold, [float $min_savings])

    bool memcache_set_compress_threshold(Memcache $memcache, int $threshold, [float $min_savings])

`Memcache::setCompressThreshold` enables automatic compression of large values.

> [!NOTE]
> This function has been added to Memcache version 2.0.0.

# Parameters

`threshold`  
Controls the minimum value length before attempting to compress automatically.

`min_saving`  
Specifies the minimum amount of savings to actually store the value compressed. The supplied value must be between 0 and 1. Default value is 0.2 giving a minimum 20% compression savings.

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcache::setCompressThreshold` example

</div>

```
<?php

/* OO API */

$memcache_obj = new Memcache;
$memcache_obj->addServer('memcache_host', 11211);
$memcache_obj->setCompressThreshold(20000, 0.2);

/* procedural API */

$memcache_obj = memcache_connect('memcache_host', 11211);
memcache_set_compress_threshold($memcache_obj, 20000, 0.2);

?>

   
```

</div>
