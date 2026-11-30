<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::rewind

Reset iterator to first entry

# Description

    void Yaf_Config_Ini::rewind()

Rewinds the internal iterator to the first configuration entry.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::rewind example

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

$config->next();
echo $config->key(), "\n";

$config->rewind();
echo $config->key(), "\n";
?>

   
```

    version
    application

       

</div>

# See Also

Yaf_Config_Ini::current

Yaf_Config_Ini::key

Yaf_Config_Ini::next

Yaf_Config_Ini::valid
