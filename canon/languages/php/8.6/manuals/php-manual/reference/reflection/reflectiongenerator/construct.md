<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::\_\_construct

Constructs a ReflectionGenerator object

# Description

<div data-wrapper="1" role="ReflectionGenerator">

public

</div>

<div data-wrapper="1" role="ReflectionGenerator">

ReflectionGenerator::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionGenerator">

Generator

</div>

<div data-wrapper="1" role="ReflectionGenerator">

generator

</div>

Constructs a `ReflectionGenerator` object.

# Parameters

`generator`  
A generator object.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::\_\_construct example

</div>

```
<?php

function gen()
{
    yield 1;
}

$gen = gen();

$reflectionGen = new ReflectionGenerator($gen);

echo <<< output
{$reflectionGen->getFunction()->name}
Line: {$reflectionGen->getExecutingLine()}
File: {$reflectionGen->getExecutingFile()}
output;

    
```

    gen
    Line: 5
    File: /path/to/file/example.php

        

</div>

# See Also

ReflectionGenerator::getFunction, ReflectionGenerator::getExecutingLine, ReflectionGenerator::getExecutingFile
