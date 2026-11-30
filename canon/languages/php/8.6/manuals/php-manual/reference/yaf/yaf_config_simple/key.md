<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::key

Get current entry key

# Description

    mixed Yaf_Config_Simple::key()

Returns the key of the current configuration entry during iteration.

# Parameters

# Return Values

The key of the current entry (string or integer), or `false` if the position is invalid.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::key example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

for ($config->rewind(); $config->valid(); $config->next()) {
    echo $config->key(), "\n";
}
?>

   
```

    application
    database

       

</div>

# See Also

Yaf_Config_Simple::current

Yaf_Config_Simple::next

Yaf_Config_Simple::rewind

Yaf_Config_Simple::valid
