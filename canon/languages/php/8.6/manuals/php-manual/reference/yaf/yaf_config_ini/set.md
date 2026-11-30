<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::set

Set a configuration value

# Description

    bool Yaf_Config_Ini::set(string $name, mixed $value)

Attempts to set a configuration value. Since `Yaf_Config_Ini` is always read-only, this method always fails and emits a warning.

# Parameters

`name`  
The configuration key to set.

`value`  
The value to assign.

# Return Values

Always returns `false` and emits a warning, because `Yaf_Config_Ini` is read-only.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::set example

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

// Read-only: the assignment always fails, and a warning is emitted
var_dump($config->set('database.host', '192.0.2.10'));

echo $config->get('database.host'), "\n";
?>

   
```

    bool(false)
    localhost

       

</div>

# See Also

Yaf_Config_Ini::get

Yaf_Config_Ini::readonly
