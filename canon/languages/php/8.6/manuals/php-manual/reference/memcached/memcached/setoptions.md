<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setoptions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setOptions

Set Memcached options

# Description

    bool Memcached::setOptions(array $options)

`Memcached::setOptions` is a variation of the Memcached::setOption that takes an array of options to be set.

# Parameters

`options`  
An associative array of options where the key is the option to set and the value is the new value for the option.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting Memcached options

</div>

```
<?php
$m = new Memcached();
var_dump($m->getOption(Memcached::OPT_HASH) == Memcached::HASH_DEFAULT);

$m->setOptions(array(Memcached::OPT_HASH => Memcached::HASH_MURMUR, Memcached::OPT_PREFIX_KEY => "widgets"));

var_dump($m->getOption(Memcached::OPT_HASH) == Memcached::HASH_DEFAULT);
echo "Prefix key is now: ", $m->getOption(Memcached::OPT_PREFIX_KEY), "\n";
?>

    
```

    bool(true)
    bool(false)
    Prefix key is now: widgets

        

</div>

# See Also

Memcached::getOption, Memcached::setOption, [Memcached Constants](#memcached.constants)
