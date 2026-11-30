<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/getserverstatus.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::getServerStatus

memcache_get_server_status

Returns server status

# Description

    int Memcache::getServerStatus(string $host, [int $port = 11211])

    int memcache_get_server_status(Memcache $memcache, string $host, [int $port = 11211])

`Memcache::getServerStatus` returns a the servers online/offline status.

> [!NOTE]
> This function has been added to Memcache version 2.1.0.

# Parameters

`host`  
Point to the host where memcached is listening for connections.

`port`  
Point to the port where memcached is listening for connections.

# Return Values

Returns a the servers status. 0 if server is failed, non-zero otherwise

# Examples

<div class="example">

<div class="title">

`Memcache::getServerStatus` example

</div>

```
<?php

/* OO API */
$memcache = new Memcache;
$memcache->addServer('memcache_host', 11211);
echo $memcache->getServerStatus('memcache_host', 11211);

/* procedural API */
$memcache = memcache_connect('memcache_host', 11211);
echo memcache_get_server_status($memcache, 'memcache_host', 11211);

?>

   
```

</div>

# See Also

Memcache::addServer

Memcache::setServerParams
