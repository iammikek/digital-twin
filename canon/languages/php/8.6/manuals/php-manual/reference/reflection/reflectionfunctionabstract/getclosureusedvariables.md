<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/getclosureusedvariables.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::getClosureUsedVariables

Returns an array of the used variables in the Closure

# Description

    array ReflectionFunctionAbstract::getClosureUsedVariables()

Returns an `array` of the used variables in the `Closure`.

# Parameters

# Return Values

Returns an `array` of the used variables in the `Closure`.

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::getClosureUsedVariables example

</div>

```
<?php

$one = 1;
$two = 2;

$function = function() use ($one, $two) {
    static $three = 3;
};

$reflector = new ReflectionFunction($function);

var_dump($reflector->getClosureUsedVariables());
?>

    
```

    array(2) {
      ["one"]=>
      int(1)
      ["two"]=>
      int(2)
    }

        

</div>

# See Also

`ReflectionFunctionAbstract::getClosureScopeClass`, `ReflectionFunctionAbstract::getClosureThis`
