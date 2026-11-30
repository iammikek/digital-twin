<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::offsetGet

Get a value (ArrayAccess)

# Description

    mixed Yaf_Config_Ini::offsetGet(mixed $name)

Retrieves a configuration value by key. This method is an alias of Yaf_Config_Ini::get and is called when array syntax is used to read a configuration object.

# Parameters

`name`  
The configuration key to retrieve.

# Return Values

The value associated with `name`, or `null` if the key does not exist.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::offsetGet example

</div>

```
<?php
/**
 * Assume /etc/myapp/application.ini contains:
 * [common]
 * application.name = "MyApp"
 * database.host    = "localhost"
 * database.port    = 3306
 */
$config = new Yaf_Config_Ini('/etc/myapp/application.ini', 'common');

echo $config['application.name'], "\n"; // dot notation, as in get()
echo $config['database']['host'], "\n"; // nested access
var_dump($config['cache.enable']);      // missing key
?>

   
```

    MyApp
    localhost
    NULL

       

</div>

# See Also

Yaf_Config_Ini::get

Yaf_Config_Ini::offsetSet

Yaf_Config_Ini::offsetUnset
