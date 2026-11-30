<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::offsetGet

Get a value (ArrayAccess)

# Description

    mixed Yaf_Config_Simple::offsetGet(mixed $name)

Retrieves a configuration value by key. This method is an alias of Yaf_Config_Simple::get and is called when array syntax is used to read a configuration object.

# Parameters

`name`  
The configuration key to retrieve.

# Return Values

The value associated with `name`, or `null` if the key does not exist.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::offsetGet example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

// Array values are wrapped in a Yaf_Config_Simple object
echo $config['application']->name, "\n";
echo $config['database']['host'], "\n";
var_dump($config['missing']);
?>

   
```

    MyApp
    localhost
    NULL

       

</div>

# See Also

Yaf_Config_Simple::get

Yaf_Config_Simple::offsetSet

Yaf_Config_Simple::offsetUnset
