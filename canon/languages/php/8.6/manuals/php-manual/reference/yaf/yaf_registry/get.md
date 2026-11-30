<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_registry/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Registry::get

Retrieve an item from registry

# Description

    mixed Yaf_Registry::get(string $name)

Retrieves a value from the registry.

# Parameters

`name`  
The name of the registry entry.

# Return Values

The value stored under `name`, or `null` if there is no entry with that name.

# Examples

<div class="example">

<div class="title">

Yaf_Registry::get example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $redis = Yaf_Registry::get("redis");
        if ($redis === null) {
            throw new Exception("the redis connection is not registered");
        }

        $this->getView()->assign("visits", $redis->get("site:visits"));

        return true;
    }
}
?>

   
```

</div>

# See Also

Yaf_Registry::set

Yaf_Registry::has

Yaf_Registry::del
