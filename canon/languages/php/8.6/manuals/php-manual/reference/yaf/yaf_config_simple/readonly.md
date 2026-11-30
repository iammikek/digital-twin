<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_config_simple/readonly.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Config_Simple::readonly

Check if configuration is read-only

# Description

    bool Yaf_Config_Simple::readonly()

Checks whether the configuration is read-only.

# Parameters

# Return Values

Returns `true` if the configuration is read-only, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Config_Simple::readonly example

</div>

```
<?php
$writable = new Yaf_Config_Simple(['env' => 'development']);
var_dump($writable->readonly());

$frozen = new Yaf_Config_Simple(['env' => 'development'], true);
var_dump($frozen->readonly());
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

Yaf_Config_Simple::set
