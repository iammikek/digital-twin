<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/getversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::getVersion

Get server pool version info

# Description

    array Memcached::getVersion()

`Memcached::getVersion` returns an array containing the version info for all available memcache servers.

# Parameters

# Return Values

Array of server versions, one entry per server.

# Examples

<div class="example">

<div class="title">

`Memcached::getVersion` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

print_r($m->getVersion());
?>

    
```

    Array
    (
        [localhost:11211] => 1.2.6
    )

        

</div>
