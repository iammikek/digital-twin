<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/getversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::getVersion

memcache_get_version

Return version of the server

# Description

    string Memcache::getVersion()

    string memcache_get_version(Memcache $memcache)

`Memcache::getVersion` returns a string with server's version number.

# Parameters

# Return Values

Returns a string of server version number.

# Examples

<div class="example">

<div class="title">

`Memcache::getVersion` example

</div>

```
<?php

/* OO API */
$memcache = new Memcache;
$memcache->connect('memcache_host', 11211);
echo $memcache->getVersion();

/* procedural API */
$memcache = memcache_connect('memcache_host', 11211);
echo memcache_get_version($memcache);

?>

   
```

</div>

# See Also

Memcache::getExtendedStats

Memcache::getStats
