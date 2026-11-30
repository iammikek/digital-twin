<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::toArray

Export configuration as array

# Description

    array Yaf_Config_Ini::toArray()

Returns the entire configuration as a plain PHP array.

# Parameters

# Return Values

The configuration data as an array.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::toArray example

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

print_r($config->toArray());
?>

   
```

    Array
    (
        [application] => Array
            (
                [name] => MyApp
            )

        [database] => Array
            (
                [host] => localhost
                [port] => 3306
            )

    )

       

</div>

# See Also

Yaf_Config_Ini::get
