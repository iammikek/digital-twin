<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-getenv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_getenv

Get an Apache subprocess_env variable

# Description

    string apache_getenv(string $variable, [bool $walk_to_top = false])

Retrieve an Apache environment variable specified by `variable`.

# Parameters

`variable`  
The Apache environment variable

`walk_to_top`  
Whether to get the top-level variable available to all Apache layers.

# Return Values

The value of the Apache environment variable on success, or `false` on failure

# Examples

<div class="example">

<div class="title">

`apache_getenv` example

</div>

The example above shows how to retrieve the value of the Apache environment variable `SERVER_ADDR`.

```
<?php
$ret = apache_getenv("SERVER_ADDR");
echo $ret;
?>

    
```

    42.24.42.240

        

</div>

# See Also

`apache_setenv`, `getenv`, [Superglobals](#language.variables.superglobals)
