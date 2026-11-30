<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_registry/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Registry::set

Add an item into registry

# Description

    bool Yaf_Registry::set(string $name, mixed $value)

Stores a value in the registry. Setting an already existing name overwrites its previous value.

# Parameters

`name`  
The name of the registry entry.

`value`  
The value to store; it may be of any type, including objects.

# Return Values

Returns `true` on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Registry::set example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initRedis(Yaf_Dispatcher $dispatcher)
    {
        $config = Yaf_Application::app()->getConfig()->redis;

        $redis = new Redis();
        $redis->connect($config->host, $config->port);

        /* the connection is now available to the whole application */
        Yaf_Registry::set("redis", $redis);
    }
}
?>

   
```

</div>

# See Also

Yaf_Registry::get

Yaf_Registry::has

Yaf_Registry::del
