<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/gettentativereturntype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::getTentativeReturnType

Returns the tentative return type associated with the function

# Description

    ReflectionType ReflectionFunctionAbstract::getTentativeReturnType()

Returns the [tentative return type](#class.returntypewillchange) associated with the function.

# Parameters

# Return Values

Returns a `ReflectionType` object if a tentative return type is specified, `null` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::getTentativeReturnType example

</div>

```
<?php

$method = new ReflectionMethod(\ArrayAccess::class, 'offsetGet');
var_dump($method->getTentativeReturnType());

    
```

    object(ReflectionNamedType)#2 (0) {
    }

        

</div>

# See Also

ReflectionFunctionAbstract::getReturnType, ReflectionFunctionAbstract::hasTentativeReturnType, [Return Type Compatibility with Internal Classes](#language.oop5.inheritance.internal-classes)
