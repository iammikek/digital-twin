<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::get

Retrieve a configuration value

# Description

    mixed Yaf_Config_Simple::get([string $name = NULL])

Retrieves a configuration value by name. If `name` is omitted or `null`, the configuration object itself is returned.

# Parameters

`name`  
The configuration key to retrieve.

# Return Values

The value associated with `name`. Array values are wrapped in a `Yaf_Config_Simple` object. Returns `null` if the key does not exist, or the configuration object itself when `name` is `null`.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::get example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

// Array values are wrapped in a Yaf_Config_Simple object
echo $config->get('database')->host, "\n";
echo $config->get('application')->name, "\n";
var_dump($config->get('missing'));
?>

   
```

    localhost
    MyApp
    NULL

       

</div>

# See Also

Yaf_Config_Simple::set

Yaf_Config_Simple::toArray
