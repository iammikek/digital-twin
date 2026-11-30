<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiontype/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionType::\_\_toString

To string

# Description

    string ReflectionType::__toString()

Gets the parameter type name.

# Parameters

# Return Values

Returns the type of the parameter.

# Changelog

| Version | Description                                         |
|---------|-----------------------------------------------------|
| 8.0.0   | ReflectionType::\_\_toString has been undeprecated. |
| 7.1.0   | ReflectionType::\_\_toString has been deprecated.   |

# Examples

<div class="example">

<div class="title">

ReflectionType::\_\_toString example

</div>

```
<?php
function someFunction(string $param) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParam = $reflectionFunc->getParameters()[0];

echo $reflectionParam->getType();

    
```

    string

        

</div>

# See Also

ReflectionNamedType::getName, ReflectionNamedType::isBuiltin, ReflectionType::allowsNull, ReflectionUnionType::getTypes, ReflectionParameter::getType
