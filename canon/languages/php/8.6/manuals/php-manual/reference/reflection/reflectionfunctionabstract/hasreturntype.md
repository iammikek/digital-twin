<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/hasreturntype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::hasReturnType

Checks if the function has a specified return type

# Description

    bool ReflectionFunctionAbstract::hasReturnType()

Checks whether the reflected function has a return type specified.

# Parameters

# Return Values

Returns `true` if the function is a specified return type, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::hasReturnType example

</div>

```
<?php

function to_int($param): int
{
    return (int) $param;
}

$reflection1 = new ReflectionFunction('to_int');
var_dump($reflection1->hasReturnType());

    
```

    bool(true)

        

</div>

<div class="example">

<div class="title">

Usage on built-in functions

</div>

```
<?php

$reflection2 = new ReflectionFunction('array_merge');

var_dump($reflection2->hasReturnType());

    
```

    bool(false)

        

</div>

# See Also

ReflectionFunctionAbstract::getReturnType
