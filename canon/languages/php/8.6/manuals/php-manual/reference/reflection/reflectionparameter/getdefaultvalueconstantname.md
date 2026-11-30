<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/getdefaultvalueconstantname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::getDefaultValueConstantName

Returns the default value's constant name if default value is constant or null

# Description

    string ReflectionParameter::getDefaultValueConstantName()

Returns the default value's constant name of the parameter of any user-defined or internal function or method, if default value is constant or null. If the parameter is not optional a `ReflectionException` will be thrown.

# Parameters

# Return Values

Returns string on success or `null` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This method now allows getting the default values' constant names of built-in functions and built-in class methods. Previously, a `ReflectionException` was thrown. |

# Examples

<div class="example">

<div class="title">

Getting default values' constant names of function parameters

</div>

```
<?php
function foo($test, $bar = PHP_INT_MIN)
{
    echo $test . $bar;
}

$function = new ReflectionFunction('foo');

foreach ($function->getParameters() as $param) {
    echo 'Name: ' . $param->getName() . PHP_EOL;
    if ($param->isOptional()) {
        echo 'Default value: ' . $param->getDefaultValueConstantName() . PHP_EOL;
    }
    echo PHP_EOL;
}
?>

    
```

    Name: test

    Name: bar
    Default value: PHP_INT_MIN

       

</div>

# See Also

ReflectionParameter::isOptional, ReflectionParameter::isDefaultValueConstant, ReflectionParameter::getDefaultValue
