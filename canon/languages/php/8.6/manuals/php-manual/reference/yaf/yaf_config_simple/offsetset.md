<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::offsetSet

Set a configuration value (ArrayAccess)

# Description

    void Yaf_Config_Simple::offsetSet(mixed $name, mixed $value)

Sets a configuration value using array syntax. This method is an alias of Yaf_Config_Simple::set. The assignment fails silently if the configuration is read-only.

# Parameters

`name`  
The configuration key to set.

`value`  
The value to assign.

# Return Values

No value is returned. The assignment fails if the configuration is read-only.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::offsetSet example

</div>

```
<?php
$config = new Yaf_Config_Simple(['env' => 'development']);

// Writable by default
$config['env'] = 'production';
$config['cache'] = ['enable' => true];
echo $config['env'], "\n";
var_dump($config['cache']['enable']);

// Assignments to a read-only configuration fail silently
$frozen = new Yaf_Config_Simple(['env' => 'development'], true);
$frozen['env'] = 'production';
echo $frozen['env'], "\n";
?>

   
```

    production
    bool(true)
    development

       

</div>

# See Also

Yaf_Config_Simple::set

Yaf_Config_Simple::offsetGet

Yaf_Config_Simple::offsetUnset
