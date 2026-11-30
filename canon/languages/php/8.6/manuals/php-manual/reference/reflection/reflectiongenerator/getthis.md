<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/getthis.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::getThis

Gets the

\$this

value of the generator

# Description

    object ReflectionGenerator::getThis()

Get the `$this` value that the generator has access to.

# Parameters

# Return Values

Returns the `$this` value, or `null` if the generator was not created in a class context.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::getThis example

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

var_dump($reflectionGen->getThis());

    
```

    object(GenExample)#3 (0) {
    }

        

</div>

# See Also

ReflectionGenerator::getFunction, ReflectionGenerator::getTrace
