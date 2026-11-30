<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isfinal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isFinal

Checks if class is final

# Description

    bool ReflectionClass::isFinal()

Checks if a class is final.

# Parameters

# Return Values

Returns `true` if the class is final or `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionClass::isFinal example

</div>

```
<?php
class       TestClass { }
final class TestFinalClass { }

$normalClass = new ReflectionClass('TestClass');
$finalClass  = new ReflectionClass('TestFinalClass');

var_dump($normalClass->isFinal());
var_dump($finalClass->isFinal());

?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionClass::isAbstract, [Final Keyword](#language.oop5.final)
