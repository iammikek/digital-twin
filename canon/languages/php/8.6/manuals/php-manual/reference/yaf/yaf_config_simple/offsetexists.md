<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::offsetExists

Check if a key exists (ArrayAccess)

# Description

    bool Yaf_Config_Simple::offsetExists(mixed $name)

Checks whether a configuration key exists. This method is an alias of Yaf_Config_Simple::\_\_isset and is called when `isset()` is used with array syntax on a configuration object.

# Parameters

`name`  
The configuration key to check.

# Return Values

Returns `true` if the key exists, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::offsetExists example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

var_dump(isset($config['database']));
var_dump($config->offsetExists('database'));
var_dump(isset($config['cache']));
?>

   
```

    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Config_Simple::get

Yaf_Config_Simple::\_\_isset
