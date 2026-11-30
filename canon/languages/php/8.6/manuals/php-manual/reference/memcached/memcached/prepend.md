<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/prepend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::prepend

Prepend data to an existing item

# Description

    bool Memcached::prepend(string $key, string $value)

`Memcached::prepend` prepends the given `value` string to the value of an existing item. The reason that `value` is forced to be a string is that prepending mixed types is not well-defined.

> [!NOTE]
> If the `Memcached::OPT_COMPRESSION` is enabled, the operation will fail and a warning will be issued, because prepending compressed data to a value that is potentially already compressed is not possible.

# Parameters

`key`  
The key of the item to prepend the data to.

`value`  
The string to prepend.

# Return Values

Returns `null` when compression is on.

# Errors/Exceptions

Returns `null` and raises an `E_WARNING` when compression is enabled.

# Examples

<div class="example">

<div class="title">

`Memcached::prepend` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);
$m->setOption(Memcached::OPT_COMPRESSION, false);

$m->set('foo', 'abc');
$m->prepend('foo', 'def');
var_dump($m->get('foo'));
?>

    
```

    string(6) "defabc"

        

</div>

# See Also

Memcached::prependByKey, Memcached::append
