<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/getfunction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::getFunction

Gets the function name of the generator

# Description

    ReflectionFunctionAbstract ReflectionGenerator::getFunction()

Enables the function name of the generator to be obtained by returning a class derived from `ReflectionFunctionAbstract`.

# Parameters

# Return Values

Returns a `ReflectionFunctionAbstract` class. This will be `ReflectionFunction` for functions, or `ReflectionMethod` for methods.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | ReflectionGenerator::getFunction may now be called after the generator finished executing. |

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::getFunction example

</div>

```
<?php

function gen()
{
    yield 1;
}

$gen = gen();

$reflectionGen = new ReflectionGenerator($gen);

var_dump($reflectionGen->getFunction());

    
```

    object(ReflectionFunction)#3 (1) {
      ["name"]=>
      string(3) "gen"
    }

        

</div>

# See Also

ReflectionGenerator::getThis, ReflectionGenerator::getTrace
