<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/addservers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::addServers

Add multiple servers to the server pool

# Description

    bool Memcached::addServers(array $servers)

`Memcached::addServers` adds `servers` to the server pool. Each entry in `servers` is supposed to be an array containing hostname, port, and, optionally, weight of the server. No connection is established to the servers at this time.

The same server may appear multiple times in the server pool, because no duplication checks are made. This is not advisable; instead, use the `weight` option to increase the selection weighting of this server.

# Parameters

`array`  
Array of the servers to add to the pool.

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcached::addServers` example

</div>

```
<?php
$m = new Memcached();

$servers = array(
    array('mem1.domain.com', 11211, 33),
    array('mem2.domain.com', 11211, 67)
);
$m->addServers($servers);
?>

    
```

</div>

# See Also

Memcached::addServer, Memcached::resetServerList
