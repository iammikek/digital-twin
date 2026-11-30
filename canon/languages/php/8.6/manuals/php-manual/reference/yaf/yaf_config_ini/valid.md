<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::valid

Check if current position is valid

# Description

    bool Yaf_Config_Ini::valid()

Checks whether the current iterator position is valid.

# Parameters

# Return Values

Returns `true` if the current position is valid, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::valid example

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

Yaf_Config_Ini::current

Yaf_Config_Ini::key

Yaf_Config_Ini::next

Yaf_Config_Ini::rewind
