<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getserverbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getServerByKey

Map a key to a server

# Description

    array Memcached::getServerByKey(string $server_key)

`Memcached::getServerByKey` returns the server that would be selected by a particular `server_key` in all the `Memcached::*ByKey` operations.

# Parameters

`server_key`  

# Return Values

Returns an array containing three keys of `host`, `port`, and `weight` on success.

# Examples

<div class="example">

<div class="title">

`Memcached::getServerByKey` example

</div>

```
<?php
$m = new Memcached();
$m->addServers(array(
    array('mem1.domain.com', 11211, 40),
    array('mem2.domain.com', 11211, 40),
    array('mem3.domain.com', 11211, 20),
));

$m->setOption(Memcached::OPT_LIBKETAMA_COMPATIBLE, true);

var_dump($m->getServerByKey('user'));
var_dump($m->getServerByKey('log'));
var_dump($m->getServerByKey('ip'));
?>

    
```

    array(3) {
      ["host"]=>
      string(15) "mem3.domain.com"
      ["port"]=>
      int(11211)
      ["weight"]=>
      int(20)
    }
    array(3) {
      ["host"]=>
      string(15) "mem2.domain.com"
      ["port"]=>
      int(11211)
      ["weight"]=>
      int(40)
    }
    array(3) {
      ["host"]=>
      string(15) "mem2.domain.com"
      ["port"]=>
      int(11211)
      ["weight"]=>
      int(40)
    }

        

</div>
