<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/fetchall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::fetchAll

Fetch all the remaining results

# Description

    array Memcached::fetchAll()

`Memcached::fetchAll` retrieves all the remaining results from the last request.

# Parameters

# Return Values

Returns the results.

# Examples

<div class="example">

<div class="title">

`Memcached::getDelayed` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$m->set('int', 99);
$m->set('string', 'a simple string');
$m->set('array', array(11, 12));

$m->getDelayed(array('int', 'array'), true);
var_dump($m->fetchAll());
?>

    
```

    array(2) {
      [0]=>
      array(3) {
        ["key"]=>
        string(3) "int"
        ["value"]=>
        int(99)
        ["cas"]=>
        float(2363)
      }
      [1]=>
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
    }

        

</div>

# See Also

Memcached::fetch, Memcached::getDelayed
