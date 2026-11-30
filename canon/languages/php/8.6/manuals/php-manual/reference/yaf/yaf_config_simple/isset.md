<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/isset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::\_\_isset

Check if a key exists

# Description

    bool Yaf_Config_Simple::__isset(string $name)

Checks whether a configuration key exists. This method is invoked when `isset()` is used on a configuration object.

# Parameters

`name`  
The configuration key to check.

# Return Values

Returns `true` if the key exists, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::\_\_isset example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'application' => ['name' => 'MyApp'],
    'database'    => ['host' => 'localhost'],
]);

var_dump(isset($config->application));
var_dump($config->__isset('application'));
var_dump(isset($config->cache));
?>

   
```

    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Config_Simple::get

Yaf_Config_Simple::offsetExists
