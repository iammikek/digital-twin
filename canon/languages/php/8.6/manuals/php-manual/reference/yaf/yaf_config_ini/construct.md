<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::\_\_construct

Constructor of Yaf_Config_Ini

# Description

public

Yaf_Config_Ini::\_\_construct

mixed

config_file

string

section

NULL

Creates a new `Yaf_Config_Ini` instance from an INI file or an array. The resulting configuration is always read-only.

# Parameters

`config_file`  
The path to an INI file, or an array of configuration values.

`section`  
The INI section name to load. If omitted, all sections are loaded.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::\_\_construct example

</div>

```
<?php
/**
 * Assume /etc/myapp/application.ini contains:
 * [common]
 * application.name = "MyApp"
 * database.host    = "localhost"
 * database.port    = 3306
 *
 * [production : common]
 * log.level        = "warning"
 */

// Load only the "production" section, which inherits from "common"
$config = new Yaf_Config_Ini('/etc/myapp/application.ini', 'production');

echo $config->application->name, "\n";
echo $config->database->host, "\n";
echo $config->log->level, "\n";
?>

   
```

    MyApp
    localhost
    warning

       

</div>

# See Also

Yaf_Config_Ini::get

Yaf_Config_Ini::set

Yaf_Config_Ini::readonly
