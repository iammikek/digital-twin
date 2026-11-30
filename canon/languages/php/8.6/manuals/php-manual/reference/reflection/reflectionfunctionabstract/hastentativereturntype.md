<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/hastentativereturntype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::hasTentativeReturnType

Returns whether the function has a tentative return type

# Description

    bool ReflectionFunctionAbstract::hasTentativeReturnType()

Returns whether the function has a [tentative return type](#class.returntypewillchange).

# Parameters

# Return Values

Returns `true` if the function has a tentative return type, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::hasTentativeReturnType example

</div>

```
<?php

$method = new ReflectionMethod(\ArrayAccess::class, 'offsetGet');
var_dump($method->hasTentativeReturnType());

    
```

    bool(true)

        

</div>

# See Also

ReflectionFunctionAbstract::getTentativeReturnType, ReflectionFunctionAbstract::hasReturnType, [Return Type Compatibility with Internal Classes](#language.oop5.inheritance.internal-classes)
