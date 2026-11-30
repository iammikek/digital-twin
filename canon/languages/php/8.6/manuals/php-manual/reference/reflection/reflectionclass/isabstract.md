<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isabstract.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isAbstract

Checks if class is abstract

# Description

    bool ReflectionClass::isAbstract()

Checks if the class is abstract.

# Parameters

# Return Values

Returns `true` if the class is abstract or `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionClass::isAbstract example

</div>

```
<?php
class          TestClass { }
abstract class TestAbstractClass { }

$testClass     = new ReflectionClass('TestClass');
$abstractClass = new ReflectionClass('TestAbstractClass');

var_dump($testClass->isAbstract());
var_dump($abstractClass->isAbstract());
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionClass::isInterface, [Class Abstraction](#language.oop5.abstract)
