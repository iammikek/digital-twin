<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/hastype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::hasType

Checks if parameter has a type

# Description

    bool ReflectionParameter::hasType()

Checks if the parameter has a type associated with it.

# Parameters

# Return Values

`true` if a type is specified, `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionParameter::hasType example

</div>

```
<?php
function someFunction(string $param, $param2 = null) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParams = $reflectionFunc->getParameters();

var_dump($reflectionParams[0]->hasType());
var_dump($reflectionParams[1]->hasType());

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

ReflectionParameter::getType
