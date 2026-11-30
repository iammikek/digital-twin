<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getinientries.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getINIEntries

Gets extension ini entries

# Description

    array ReflectionExtension::getINIEntries()

Get the ini entries for an extension.

# Parameters

# Return Values

An associative `array` with the ini entries as keys, with their defined values as values.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getINIEntries example

</div>

```
<?php
$ext = new ReflectionExtension('mysql');

print_r($ext->getINIEntries());
?>

    
```

    Array
    (
        [mysql.allow_persistent] => 1
        [mysql.max_persistent] => -1
        [mysql.max_links] => -1
        [mysql.default_host] => 
        [mysql.default_user] => 
        [mysql.default_password] => 
        [mysql.default_port] => 
        [mysql.default_socket] => 
        [mysql.connect_timeout] => 60
        [mysql.trace_mode] => 
        [mysql.allow_local_infile] => 1
        [mysql.cache_size] => 2000
    )

        

</div>

# See Also

`ini_get_all`, ReflectionExtension::getConstants
