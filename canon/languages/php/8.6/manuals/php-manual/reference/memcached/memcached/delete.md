<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::delete

Delete an item

# Description

    bool Memcached::delete(string $key, [int $time = 0])

Delete the `key` from the server.

# Parameters

`key`  
The key to be deleted.

`time`  
The amount of time the server will wait to delete the item.

# Return Values

The Memcached::getResultCode will return `Memcached::RES_NOTFOUND` if the key does not exist.

# Examples

<div class="example">

<div class="title">

`Memcached::delete` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

$m->delete('key1');
?>

    
```

</div>

# See Also

Memcached::deleteByKey, Memcached::deleteMulti
