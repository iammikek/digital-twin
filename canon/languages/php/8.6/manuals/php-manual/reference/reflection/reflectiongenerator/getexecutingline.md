<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/getexecutingline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::getExecutingLine

Gets the currently executing line of the generator

# Description

    int ReflectionGenerator::getExecutingLine()

Get the currently executing line number of the generator.

# Parameters

# Return Values

Returns the line number of the currently executing statement in the generator.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::getExecutingLine example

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

echo "Line: {$reflectionGen->getExecutingLine()}";

    
```

    Line: 7

        

</div>

# See Also

ReflectionGenerator::getExecutingGenerator, ReflectionGenerator::getExecutingFile
