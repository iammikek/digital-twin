<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::current

Get current entry value

# Description

    mixed Yaf_Config_Simple::current()

Returns the value of the current configuration entry during iteration. Array values are wrapped in a `Yaf_Config_Abstract` object.

# Parameters

# Return Values

The value of the current entry, or `false` if the position is invalid.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::current example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'version'     => '1.0',
]);

$config->rewind();
while ($config->valid()) {
    $value = $config->current();
    if ($value instanceof Yaf_Config_Abstract) {
        echo $config->key(), " => <config node>\n";
    } else {
        echo $config->key(), " => ", $value, "\n";
    }
    $config->next();
}
?>

   
```

    application => <config node>
    version => 1.0

       

</div>

# See Also

Yaf_Config_Simple::key

Yaf_Config_Simple::next

Yaf_Config_Simple::rewind

Yaf_Config_Simple::valid
