<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/setbykey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::setByKey

Store an item on a specific server

# Description

    bool Memcached::setByKey(string $server_key, string $key, mixed $value, [int $expiration = 0])

`Memcached::setByKey` is functionally equivalent to Memcached::set, except that the free-form `server_key` can be used to map the `key` to a specific server. This is useful if you need to keep a bunch of related keys on a certain server.

# Parameters

`server_key`  

`key`  

`value`  

`expiration`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Memcached::setByKey` example

</div>

```
<?php
$m = new Memcached();
$m->addServer('localhost', 11211);

/* keep IP blocks on a certain server */
$m->setByKey('api-cache', 'block-ip:169.254.253.252', 1);
$m->setByKey('api-cache', 'block-ip:169.127.127.202', 1);
?>

    
```

</div>

# See Also

Memcached::set
