<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-setenv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_setenv

Set an Apache subprocess_env variable

# Description

    bool apache_setenv(string $variable, string $value, [bool $walk_to_top = false])

`apache_setenv` sets the value of the Apache environment variable specified by `variable`.

> [!NOTE]
> When setting an Apache environment variable, the corresponding `$_SERVER` variable is not changed.

# Parameters

`variable`  
The environment variable that's being set.

`value`  
The new `variable` value.

`walk_to_top`  
Whether to set the top-level variable available to all Apache layers.

# Return Values

# Examples

<div class="example">

<div class="title">

Setting an Apache environment variable using `apache_setenv`

</div>

```
<?php
apache_setenv("EXAMPLE_VAR", "Example Value");
?>

    
```

</div>

# Notes

> [!NOTE]
> `apache_setenv` can be paired up with `apache_getenv` across separate pages or for setting variables to pass to Server Side Includes (.shtml) that have been included in PHP scripts.

# See Also

`apache_getenv`
