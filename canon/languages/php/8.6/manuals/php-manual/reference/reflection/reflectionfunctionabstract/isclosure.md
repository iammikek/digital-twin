<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/isclosure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::isClosure

Checks if closure

# Description

    bool ReflectionFunctionAbstract::isClosure()

Checks whether the reflected function is a `Closure`.

# Parameters

# Return Values

Returns `true` if the function is a `Closure`, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::isClosure example

</div>

```
<?php
// Non-closure
$function1 = 'str_replace';
$reflection1 = new ReflectionFunction($function1);
var_dump($reflection1->isClosure());

// Closure
$function2 = function () {};
$reflection2 = new ReflectionFunction($function2);
var_dump($reflection2->isClosure());
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionFunctionAbstract::isGenerator
