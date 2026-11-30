<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::next

Advance to next entry

# Description

    void Yaf_Config_Ini::next()

Moves the internal iterator to the next configuration entry.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::next example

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
echo $config->key(), "\n";

$config->next();
echo $config->key(), "\n";

$config->next(); // past the last entry
var_dump($config->valid());
?>

   
```

    application
    version
    bool(false)

       

</div>

# See Also

Yaf_Config_Ini::current

Yaf_Config_Ini::key

Yaf_Config_Ini::rewind

Yaf_Config_Ini::valid
