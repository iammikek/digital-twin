<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getdependencies.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getDependencies

Gets dependencies

# Description

    array ReflectionExtension::getDependencies()

Gets dependencies, by listing both required and conflicting dependencies.

# Parameters

# Return Values

An associative `array` with dependencies as keys and either `Required`, `Optional` or `Conflicts` as the values.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getDependencies example

</div>

```
<?php
$dom = new ReflectionExtension('dom');

print_r($dom->getDependencies());
?>

    
```

    Array
    (
        [libxml] => Required
        [domxml] => Conflicts
    )

        

</div>

# See Also

ReflectionClass::getVersion
