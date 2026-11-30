<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/fetch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::fetch

Fetch the next result

# Description

    array Memcached::fetch()

`Memcached::fetch` retrieves the next result from the last request.

# Parameters

# Return Values

Returns the next result or `false` otherwise. The Memcached::getResultCode will return `Memcached::RES_END` if result set is exhausted.

# Examples

<div class="example">

<div class="title">

`Memcached::fetch` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$m->set('int', 99);
$m->set('string', 'a simple string');
$m->set('array', array(11, 12));

$m->getDelayed(array('int', 'array'), true);
while ($result = $m->fetch()) {
    var_dump($result);
}
?>

    
```

    array(3) {
      ["key"]=>
      string(3) "int"
      ["value"]=>
      int(99)
      ["cas"]=>
      float(2363)
    }
    array(3) {
      ["key"]=>
      string(5) "array"
      ["value"]=>
      array(2) {
        [0]=>
        int(11)
        [1]=>
        int(12)
      }
      ["cas"]=>
      float(2365)
    }

        

</div>

# See Also

Memcached::fetchAll, Memcached::getDelayed
