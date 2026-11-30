<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getinterfaces.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getInterfaces

Gets the interfaces

# Description

    array ReflectionClass::getInterfaces()

Gets the interfaces.

# Parameters

# Return Values

An associative `array` of interfaces, with keys as interface names and the array values as `ReflectionClass` objects.

# Examples

<div class="example">

<div class="title">

ReflectionClass::getInterfaces example

</div>

```
<?php
interface Foo { }

interface Bar { }

class Baz implements Foo, Bar { }

$rc1 = new ReflectionClass("Baz");

print_r($rc1->getInterfaces());
?>

    
```

    Array
    (
        [Foo] => ReflectionClass Object
            (
                [name] => Foo
            )

        [Bar] => ReflectionClass Object
            (
                [name] => Bar
            )

    )

        

</div>

# See Also

ReflectionClass::getInterfaceNames
