<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::set

Set a configuration value

# Description

    bool Yaf_Config_Simple::set(string $name, mixed $value)

Sets a configuration value. Fails and returns `false` if the configuration is read-only.

# Parameters

`name`  
The configuration key to set.

`value`  
The value to assign.

# Return Values

Returns `true` on success, or `false` if the configuration is read-only.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::set example

</div>

```
<?php
$config = new Yaf_Config_Simple(['env' => 'development']);

var_dump($config->set('env', 'production'));
echo $config->env, "\n";

// Read-only configurations reject the modification
$frozen = new Yaf_Config_Simple(['env' => 'development'], true);
var_dump($frozen->set('env', 'production'));
echo $frozen->env, "\n";
?>

   
```

    bool(true)
    production
    bool(false)
    development

       

</div>

# See Also

Yaf_Config_Simple::get

Yaf_Config_Simple::readonly
