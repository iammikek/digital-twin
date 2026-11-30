<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isinterface.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isInterface

Checks if the class is an interface

# Description

    bool ReflectionClass::isInterface()

Checks whether the class is an interface.

# Parameters

# Return Values

Returns `true` if the class is an interface or `false` otherwise.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::isInterface

</div>

```
<?php
interface SomeInterface {
    public function interfaceMethod();
}

$class = new ReflectionClass('SomeInterface');
var_dump($class->isInterface());
?>

    
```

    bool(true)

        

</div>

# See Also

ReflectionClass::isInstance
