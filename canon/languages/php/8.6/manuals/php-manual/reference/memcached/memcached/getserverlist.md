<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getserverlist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getServerList

Get the list of the servers in the pool

# Description

    array Memcached::getServerList()

`Memcached::getServerList` returns the list of all servers that are in its server pool.

# Parameters

# Return Values

The list of all servers in the server pool.

# Examples

<div class="example">

<div class="title">

`Memcached::getServerList` example

</div>

```
<?php
$m = new Memcached();
$m->addServers(array(
    array('mem1.domain.com', 11211, 20),
    array('mem2.domain.com', 11311, 80),
));
var_dump($m->getServerList());
?>

    
```

    array(2) {
      [0]=>
      array(3) {
        ["host"]=>
        string(15) "mem1.domain.com"
        ["port"]=>
        int(11211)
        ["weight"]=>
        int(20)
      }
      [1]=>
      array(3) {
        ["host"]=>
        string(15) "mem2.domain.com"
        ["port"]=>
        int(11311)
        ["weight"]=>
        int(80)
      }
    }

        

</div>
