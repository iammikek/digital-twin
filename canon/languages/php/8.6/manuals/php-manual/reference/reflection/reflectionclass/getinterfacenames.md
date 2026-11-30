<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getinterfacenames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getInterfaceNames

Gets the interface names

# Description

    array ReflectionClass::getInterfaceNames()

Get the interface names.

# Parameters

# Return Values

A numerical array with interface names as the values.

# Examples

<div class="example">

<div class="title">

ReflectionClass::getInterfaceNames example

</div>

```
<?php
interface Foo { }

interface Bar { }

class Baz implements Foo, Bar { }

$rc1 = new ReflectionClass("Baz");

print_r($rc1->getInterfaceNames());
?>

    
```

    Array
    (
        [0] => Foo
        [1] => Bar
    )

        

</div>

# See Also

ReflectionClass::getInterfaces
