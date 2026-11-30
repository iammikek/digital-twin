<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/getdefaultvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::getDefaultValue

Gets default parameter value

# Description

    mixed ReflectionParameter::getDefaultValue()

Gets the default value of the parameter for any user-defined or internal function or method. If the parameter is not optional a `ReflectionException` will be thrown.

# Parameters

# Return Values

The parameters default value.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This method now allows getting the default value of parameters of built-in functions and built-in class methods. Previously, a `ReflectionException` was thrown. |

# Examples

<div class="example">

<div class="title">

Getting default values of function parameters

</div>

```
<?php
function foo($test, $bar = 'baz')
{
    echo $test . $bar;
}

$function = new ReflectionFunction('foo');

foreach ($function->getParameters() as $param) {
    echo 'Name: ' . $param->getName() . PHP_EOL;
    if ($param->isOptional()) {
        echo 'Default value: ' . $param->getDefaultValue() . PHP_EOL;
    }
    echo PHP_EOL;
}
?>

    
```

    Name: test

    Name: bar
    Default value: baz

       

</div>

# See Also

ReflectionParameter::isOptional, ReflectionParameter::isDefaultValueAvailable, ReflectionParameter::getDefaultValueConstantName, ReflectionParameter::isPassedByReference
