<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/getexecutinggenerator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::getExecutingGenerator

Gets the executing

Generator

object

# Description

    Generator ReflectionGenerator::getExecutingGenerator()

Get the executing `Generator` object

# Parameters

# Return Values

Returns the currently executing `Generator` object.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::getExecutingGenerator example

</div>

```
<?php

class GenExample
{
    public function gen()
    {
        yield 1;
    }
}

$gen = (new GenExample)->gen();

$reflectionGen = new ReflectionGenerator($gen);

$gen2 = $reflectionGen->getExecutingGenerator();

var_dump($gen2 === $gen);
var_dump($gen2->current());

    
```

    bool(true)
    int(1);

        

</div>

# See Also

ReflectionGenerator::getExecutingLine, ReflectionGenerator::getExecutingFile
