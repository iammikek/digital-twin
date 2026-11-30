<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/getreturntype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::getReturnType

Gets the specified return type of a function

# Description

    ReflectionType ReflectionFunctionAbstract::getReturnType()

Gets the specified return type of a reflected function.

# Parameters

# Return Values

Returns a `ReflectionType` object if a return type is specified, `null` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::getReturnType example

</div>

```
<?php

function to_int($param) : int {
    return (int) $param;
}

$reflection1 = new ReflectionFunction('to_int');
echo $reflection1->getReturnType();

    
```

    int

        

</div>

<div class="example">

<div class="title">

Usage on built-in functions

</div>

```
<?php

$reflection2 = new ReflectionFunction('array_merge');

var_dump($reflection2->getReturnType());

    
```

    null

        

</div>

This is because many internal functions do not have types specified for their parameters or return values. It is therefore best to avoid using this method on built-in functions.

# See Also

ReflectionFunctionAbstract::hasReturnType, ReflectionType::\_\_toString
