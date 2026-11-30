<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_abstract/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Abstract::toArray

Export configuration as array

# Description

    array Yaf_Config_Abstract::toArray()

Returns the entire configuration as a plain PHP array.

# Parameters

# Return Values

The configuration data as an array, or `null` if no configuration data is loaded.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Abstract::toArray example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

print_r($config->toArray());
?>

   
```

    Array
    (
        [application] => Array
            (
                [name] => MyApp
            )

        [database] => Array
            (
                [host] => localhost
            )

    )

       

</div>

# See Also

Yaf_Config_Abstract::get

Yaf_Config_Ini::toArray

Yaf_Config_Simple::toArray
