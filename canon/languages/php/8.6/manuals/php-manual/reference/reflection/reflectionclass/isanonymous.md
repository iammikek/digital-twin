<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isanonymous.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isAnonymous

Checks if class is anonymous

# Description

    bool ReflectionClass::isAnonymous()

Checks if a class is an anonymous class.

# Parameters

# Return Values

Returns `true` if the class is anonymous or `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionClass::isAnonymous example

</div>

```
<?php
class TestClass {}
$anonClass = new class {};

$normalClass = new ReflectionClass('TestClass');
$anonClass  = new ReflectionClass($anonClass);

var_dump($normalClass->isAnonymous());
var_dump($anonClass->isAnonymous());

?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionClass::isFinal
