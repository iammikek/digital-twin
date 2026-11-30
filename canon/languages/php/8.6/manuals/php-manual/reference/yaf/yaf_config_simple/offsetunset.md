<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::offsetUnset

Remove a key (ArrayAccess)

# Description

    void Yaf_Config_Simple::offsetUnset(mixed $name)

Removes a configuration entry by key. This method is called when `unset()` is used with array syntax on a configuration object.

# Parameters

`name`  
The configuration key to remove.

# Return Values

No value is returned. A warning is emitted if the configuration is read-only.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::offsetUnset example

</div>

```
<?php
$config = new Yaf_Config_Simple([
    'cache' => ['enable' => true],
    'env'   => 'development',
]);

unset($config['cache']);
var_dump(isset($config['cache']));

// Read-only configurations cannot be modified: a warning is emitted
$frozen = new Yaf_Config_Simple(['env' => 'development'], true);
unset($frozen['env']);
var_dump(isset($frozen['env']));
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

Yaf_Config_Simple::offsetGet

Yaf_Config_Simple::offsetSet
