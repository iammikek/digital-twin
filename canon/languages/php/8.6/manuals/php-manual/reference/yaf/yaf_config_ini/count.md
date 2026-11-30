<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::count

Count configuration entries

# Description

    int Yaf_Config_Ini::count()

Returns the number of top-level configuration entries.

# Parameters

# Return Values

The number of top-level entries as an integer.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::count example

</div>

```
<?php
/**
 * Assume /etc/myapp/application.ini contains:
 * [common]
 * application.name = "MyApp"
 * database.host    = "localhost"
 * database.port    = 3306
 */
$config = new Yaf_Config_Ini('/etc/myapp/application.ini', 'common');

// Only the top-level entries ("application" and "database") are counted
var_dump(count($config));
var_dump($config->count());
?>

   
```

    int(2)
    int(2)

       

</div>

# See Also

Yaf_Config_Ini::get

Yaf_Config_Ini::toArray
