<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/readonly.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::readonly

Check if configuration is read-only

# Description

    bool Yaf_Config_Ini::readonly()

Checks whether the configuration is read-only. `Yaf_Config_Ini` is always read-only.

# Parameters

# Return Values

Always returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::readonly example

</div>

```
<?php
$config = new Yaf_Config_Ini('/etc/myapp/application.ini', 'common');

// Yaf_Config_Ini is always read-only
var_dump($config->readonly());

// Attempts to write are rejected (and a warning is emitted)
var_dump($config->set('version', '2.0'));
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Config_Ini::set
