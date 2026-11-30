<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::\_\_construct

Constructor of Yaf_Config_Simple

# Description

public

Yaf_Config_Simple::\_\_construct

array

values

bool

readonly

false

Creates a new `Yaf_Config_Simple` instance from an array of configuration values.

# Parameters

`values`  
An array of configuration values.

`readonly`  
Whether the configuration should be read-only. Defaults to `false` (writable).

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::\_\_construct example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp', 'env' => 'production'],
    'database'    => ['host' => 'localhost', 'port' => 3306],
]);

echo $config->application->name, "\n";
echo $config->database->host, "\n";

// The optional second argument makes the configuration read-only
$frozen = new Yaf_Config_Simple(['env' => 'testing'], true);
var_dump($frozen->readonly());
?>

   
```

    MyApp
    localhost
    bool(true)

       

</div>

# See Also

Yaf_Config_Simple::get

Yaf_Config_Simple::set

Yaf_Config_Simple::readonly
