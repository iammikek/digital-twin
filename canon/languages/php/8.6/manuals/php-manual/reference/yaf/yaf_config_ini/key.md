<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::key

Get current entry key

# Description

    mixed Yaf_Config_Ini::key()

Returns the key of the current configuration entry during iteration.

# Parameters

# Return Values

The key of the current entry (string or integer), or `false` if the position is invalid.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::key example

</div>

```
<?php
/**
 * Assume /etc/myapp/application.ini contains:
 * [common]
 * application.name = "MyApp"
 * version          = "1.0"
 */
$config = new Yaf_Config_Ini('/etc/myapp/application.ini', 'common');

for ($config->rewind(); $config->valid(); $config->next()) {
    echo $config->key(), "\n";
}
?>

   
```

    application
    version

       

</div>

# See Also

Yaf_Config_Ini::current

Yaf_Config_Ini::next

Yaf_Config_Ini::rewind

Yaf_Config_Ini::valid
