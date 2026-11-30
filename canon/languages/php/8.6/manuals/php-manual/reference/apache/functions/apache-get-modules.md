<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-get-modules.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_get_modules

Get a list of loaded Apache modules

# Description

    array apache_get_modules()

Get a list of loaded Apache modules.

# Parameters

# Return Values

An `array` of loaded Apache modules.

# Examples

<div class="example">

<div class="title">

`apache_get_modules` example

</div>

```
<?php
print_r(apache_get_modules());
?>

    
```

    Array
    (
        [0] => core
        [1] => http_core
        [2] => mod_so
        [3] => sapi_apache2
        [4] => mod_mime
        [5] => mod_rewrite
    )

        

</div>
