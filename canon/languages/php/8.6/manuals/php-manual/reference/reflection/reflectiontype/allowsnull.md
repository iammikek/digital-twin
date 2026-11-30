<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiontype/allowsnull.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionType::allowsNull

Checks if null is allowed

# Description

    bool ReflectionType::allowsNull()

Checks whether the parameter allows `null`.

# Parameters

# Return Values

`true` if `null` is allowed, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionType::allowsNull example

</div>

```
<?php
function someFunction(string $param, ?stdClass $param2 = null) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParams = $reflectionFunc->getParameters();

var_dump($reflectionParams[0]->getType()->allowsNull());
var_dump($reflectionParams[1]->getType()->allowsNull());

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionNamedType::isBuiltin, ReflectionType::\_\_toString, ReflectionParameter::getType
