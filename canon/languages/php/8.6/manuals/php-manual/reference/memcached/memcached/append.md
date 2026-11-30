<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::append

Append data to an existing item

# Description

    bool Memcached::append(string $key, string $value)

`Memcached::append` appends the given `value` string to the value of an existing item. The reason that `value` is forced to be a string is that appending mixed types is not well-defined.

> [!NOTE]
> If the `Memcached::OPT_COMPRESSION` is enabled, the operation will fail and a warning will be issued, because appending compressed data to a value that is potentially already compressed is not possible.

# Parameters

`key`  

`value`  
The string to append.

# Return Values

Returns `null` when compression is on.

# Errors/Exceptions

Returns `null` and raises an `E_WARNING` when compression is enabled.

# Examples

<div class="example">

<div class="title">

`Memcached::append` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);
$m->setOption(Memcached::OPT_COMPRESSION, false);

$m->set('foo', 'abc');
$m->append('foo', 'def');
var_dump($m->get('foo'));
?>

    
```

    string(6) "abcdef"

        

</div>

# See Also

Memcached::appendByKey, Memcached::prepend
