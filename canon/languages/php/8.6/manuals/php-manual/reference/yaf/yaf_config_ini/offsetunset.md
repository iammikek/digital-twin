<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_ini/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Ini::offsetUnset

Remove a key (ArrayAccess)

# Description

    void Yaf_Config_Ini::offsetUnset(mixed $name)

Removes a configuration entry by key. This method is called when `unset()` is used with array syntax on a configuration object.

# Parameters

`name`  
The configuration key to remove.

# Return Values

No value is returned. A warning is emitted if the configuration is read-only.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Ini::offsetUnset example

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

// Yaf_Config_Ini is read-only: a warning is emitted, nothing is removed
unset($config['database']);

var_dump(isset($config['database']));
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Config_Ini::offsetGet

Yaf_Config_Ini::offsetSet
