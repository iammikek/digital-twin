<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isreadonly.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isReadOnly

Checks if class is readonly

# Description

    bool ReflectionClass::isReadOnly()

Checks if a class is [readonly](#language.oop5.basic.class.readonly).

# Parameters

# Return Values

`true` if a class is readonly, `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionClass::isReadOnly example

</div>

```
<?php
class TestClass { }
readonly class TestReadOnlyClass { }

$normalClass = new ReflectionClass('TestClass');
$readonlyClass = new ReflectionClass('TestReadOnlyClass');

var_dump($normalClass->isReadOnly());
var_dump($readonlyClass->isReadOnly());

?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionClass::isAbstract, [Readonly classes](#language.oop5.basic.class.readonly)
