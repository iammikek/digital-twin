<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_registry/has.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Registry::has

Check whether an item exists

# Description

    bool Yaf_Registry::has(string $name)

Checks whether a value exists in the registry.

# Parameters

`name`  
The name of the registry entry.

# Return Values

Returns `true` if an entry with the given name exists, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Registry::has example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initRedis(Yaf_Dispatcher $dispatcher)
    {
        /* skip the work if a previous bootstrap pass already did it */
        if (Yaf_Registry::has("redis")) {
            return;
        }

        $config = Yaf_Application::app()->getConfig()->redis;

        $redis = new Redis();
        $redis->connect($config->host, $config->port);

        Yaf_Registry::set("redis", $redis);
    }
}
?>

   
```

</div>

# See Also

Yaf_Registry::get

Yaf_Registry::set

Yaf_Registry::del
