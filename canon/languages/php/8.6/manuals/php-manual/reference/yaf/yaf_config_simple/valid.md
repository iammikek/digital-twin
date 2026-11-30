<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::valid

Check if current position is valid

# Description

    bool Yaf_Config_Simple::valid()

Checks whether the current iterator position is valid.

# Parameters

# Return Values

Returns `true` if the current position is valid, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::valid example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

$config->rewind();
var_dump($config->valid());

$config->next();
var_dump($config->valid());

$config->next(); // past the last entry
var_dump($config->valid());
?>

   
```

    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Config_Simple::current

Yaf_Config_Simple::key

Yaf_Config_Simple::next

Yaf_Config_Simple::rewind
