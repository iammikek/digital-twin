<!-- Source: PHP Documentation, php/doc-en, language/predefined/generator/getreturn.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Generator::getReturn

Get the return value of a generator

# Description

    mixed Generator::getReturn()

# Parameters

# Return Values

Returns the generator's return value once it has finished executing.

# Examples

<div class="example">

<div class="title">

Generator::getReturn example

</div>

```
<?php

$gen = (function() {
    yield 1;
    yield 2;

    return 3;
})();

foreach ($gen as $val) {
    echo $val, PHP_EOL;
}

echo $gen->getReturn(), PHP_EOL;

    
```

    1
    2
    3

        

</div>
