<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::set

Store an item

# Description

    bool Memcached::set(string $key, mixed $value, [int $expiration = 0])

`Memcached::set` stores the `value` on a memcache server under the specified `key`. The `expiration` parameter can be used to control when the value is considered expired.

The value can be any valid PHP type except for resources, because those cannot be represented in a serialized form. If the `Memcached::OPT_COMPRESSION` option is turned on, the serialized value will also be compressed before storage.

# Parameters

`key`  

`value`  

`expiration`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcached::set` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$m->set('int', 99);
$m->set('string', 'a simple string');
$m->set('array', array(11, 12));
/* expire 'object' key in 5 minutes */
$m->set('object', new stdClass, time() + 300);


var_dump($m->get('int'));
var_dump($m->get('string'));
var_dump($m->get('array'));
var_dump($m->get('object'));
?>

    
```

    int(99)
    string(15) "a simple string"
    array(2) {
      [0]=>
      int(11)
      [1]=>
      int(12)
    }
    object(stdClass)#1 (0) {
    }

        

</div>

# See Also

Memcached::setByKey, Memcached::add, Memcached::replace
