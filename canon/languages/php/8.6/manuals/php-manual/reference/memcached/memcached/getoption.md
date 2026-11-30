<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getoption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getOption

Retrieve a Memcached option value

# Description

    mixed Memcached::getOption(int $option)

This method returns the value of a Memcached `option`. Some options correspond to the ones defined by libmemcached, and some are specific to the extension. See [Memcached Constants](#memcached.constants) for more information.

# Parameters

`option`  
One of the `Memcached::OPT_*` constants.

# Return Values

Returns the value of the requested option, or `false` on error.

# Examples

<div class="example">

<div class="title">

Retrieving Memcached options

</div>

```
<?php
$m = new Memcached();
var_dump($m->getOption(Memcached::OPT_COMPRESSION));
var_dump($m->getOption(Memcached::OPT_POLL_TIMEOUT));
?>

    
```

    bool(true)
    int(1000)

        

</div>

# See Also

Memcached::getOption, Memcached::setOption, [Memcached Constants](#memcached.constants)
