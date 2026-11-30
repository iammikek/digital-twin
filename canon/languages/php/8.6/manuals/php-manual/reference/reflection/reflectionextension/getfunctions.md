<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getfunctions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getFunctions

Gets extension functions

# Description

    array ReflectionExtension::getFunctions()

Get defined functions from an extension.

# Parameters

# Return Values

An associative array of `ReflectionFunction` objects, for each function defined in the extension with the keys being the function names. If no function are defined, an empty array is returned.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getFunctions example

</div>

```
<?php
$dom = new ReflectionExtension('SimpleXML');

print_r($dom->getFunctions());
?>

    
```

    Array
    (
        [simplexml_load_file] => ReflectionFunction Object
            (
                [name] => simplexml_load_file
            )

        [simplexml_load_string] => ReflectionFunction Object
            (
                [name] => simplexml_load_string
            )

        [simplexml_import_dom] => ReflectionFunction Object
            (
                [name] => simplexml_import_dom
            )

    )

        

</div>

# See Also

ReflectionExtension::getClasses, `get_extension_funcs`
