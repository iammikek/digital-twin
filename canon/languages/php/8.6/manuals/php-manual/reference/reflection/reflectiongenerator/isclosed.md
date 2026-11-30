<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/isclosed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::isClosed

Checks if execution finished

# Description

    bool ReflectionGenerator::isClosed()

Returns whether the execution reached the end of the function, a return statement or if an exception was thrown.

# Parameters

# Return Values

Returns whether the generator finished executing.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::isClosed example

</div>

```
<?php

function gen()
{
    yield 'a';
    yield 'a';
}

$gen = gen();
$reflectionGen = new ReflectionGenerator($gen);

foreach ($gen as $value) {
    echo $value, PHP_EOL;
    var_dump($reflectionGen->isClosed());
}

var_dump($reflectionGen->isClosed());

?>

   
```

    a
    bool(false)
    a
    bool(false)
    bool(true)

       

</div>
