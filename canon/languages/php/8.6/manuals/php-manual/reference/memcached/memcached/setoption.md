<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setoption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setOption

Set a Memcached option

# Description

    bool Memcached::setOption(int $option, mixed $value)

This method sets the value of a Memcached `option`. Some options correspond to the ones defined by libmemcached, and some are specific to the extension.

# Parameters

`option`  
One of the `Memcached::OPT_*` constant. See [Memcached Constants](#memcached.constants) for more information.

`value`  
The value to be set.

> [!NOTE]
> The options listed below require values specified via constants. `Memcached::OPT_HASH` requires `Memcached::HASH_*` values., `Memcached::OPT_DISTRIBUTION` requires `Memcached::DISTRIBUTION_*` values., `Memcached::OPT_SERIALIZER` requires `Memcached::SERIALIZER_*` values., `Memcached::OPT_COMPRESSION_TYPE` requires `Memcached::COMPRESSION_*` values.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting a Memcached option

</div>

```
<?php
$m = new Memcached();
var_dump($m->getOption(Memcached::OPT_HASH) == Memcached::HASH_DEFAULT);
$m->setOption(Memcached::OPT_HASH, Memcached::HASH_MURMUR);
$m->setOption(Memcached::OPT_PREFIX_KEY, "widgets");
echo "Prefix key is now: ", $m->getOption(Memcached::OPT_PREFIX_KEY), "\n";
?>

    
```

    bool(true)
    Prefix key is now: widgets

        

</div>

# See Also

Memcached::getOption, Memcached::setOptions, [Memcached Constants](#memcached.constants)
