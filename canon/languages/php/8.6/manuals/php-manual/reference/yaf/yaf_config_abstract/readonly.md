<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_abstract/readonly.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Abstract::readonly

Check if configuration is read-only

# Description

    bool Yaf_Config_Abstract::readonly()

Checks whether the configuration is read-only. This method is abstract and must be implemented by subclasses.

# Parameters

# Return Values

Returns `true` if the configuration is read-only, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Abstract::readonly example

</div>

```
<?php
$ini = new Yaf_Config_Ini('/etc/myapp/application.ini', 'common');
var_dump($ini->readonly()); // Yaf_Config_Ini is always read-only

$writable = new Yaf_Config_Simple(['env' => 'development']);
var_dump($writable->readonly());

$frozen = new Yaf_Config_Simple(['env' => 'development'], true);
var_dump($frozen->readonly());
?>

   
```

    bool(true)
    bool(false)
    bool(true)

       

</div>

# See Also

Yaf_Config_Abstract::set

Yaf_Config_Ini::readonly

Yaf_Config_Simple::readonly
