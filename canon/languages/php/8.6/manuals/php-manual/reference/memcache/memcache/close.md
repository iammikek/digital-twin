<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::close

memcache_close

Close memcached server connection

# Description

    bool Memcache::close()

    bool memcache_close(Memcache $memcache)

`Memcache::close` closes connection to memcached server. This function doesn't close persistent connections, which are closed only during web-server shutdown/restart.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcache::close` example

</div>

```
<?php

/* procedural API */
$memcache_obj = memcache_connect('memcache_host', 11211);
/*
do something here...
*/
memcache_close($memcache_obj);

/* OO API */
$memcache_obj = new Memcache;
$memcache_obj->connect('memcache_host', 11211);
/*
do something here...
*/
$memcache_obj->close();

?>

   
```

</div>

# See Also

Memcache::connect

Memcache::pconnect
