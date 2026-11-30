<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_abstract/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Abstract::set

Set a configuration value

# Description

    bool Yaf_Config_Abstract::set(string $name, mixed $value)

Sets a configuration value. This method is abstract and must be implemented by subclasses. Read-only configurations will reject modifications.

# Parameters

`name`  
The configuration key to set.

`value`  
The value to assign.

# Return Values

Returns `true` on success, or `false` on failure (e.g. when the configuration is read-only).

# Examples

<div class="example">

<div class="title">

Yaf_Config_Abstract::set example

</div>

```
<?php
$config = new Yaf_Config_Simple(['env' => 'development']);
var_dump($config->set('env', 'production'));
echo $config->env, "\n";

// Read-only implementations reject the modification
$ini = new Yaf_Config_Ini('/etc/myapp/application.ini', 'common');
var_dump($ini->set('env', 'production'));
?>

   
```

    bool(true)
    production
    bool(false)

       

</div>

# See Also

Yaf_Config_Abstract::get

Yaf_Config_Abstract::readonly
