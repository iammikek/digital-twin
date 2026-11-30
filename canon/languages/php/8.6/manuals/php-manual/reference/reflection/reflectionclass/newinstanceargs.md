<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/newinstanceargs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::newInstanceArgs

Creates a new class instance from given arguments

# Description

    object ReflectionClass::newInstanceArgs([array $args = []])

Creates a new instance of the class, the given arguments are passed to the class constructor.

# Parameters

`args`  
The parameters to be passed to the class constructor as an `array`.

If the keys of `args` are all numeric, the keys are ignored and each element is passed to the constructor as a positional argument, in order.

If any keys of `args` are strings, those elements are passed to the constructor as named arguments, with the name given by the key.

An Error is thrown if a numeric key in `args` appears after a string key, or if a string key does not match the name of any constructor parameter.

# Return Values

Returns a new instance of the class, or `null` on failure.

# Errors/Exceptions

A `ReflectionException` if the class constructor is not public.

A `ReflectionException` if the class does not have a constructor and the `args` parameter contains one or more parameters.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `args` keys will now be interpreted as parameter names, instead of being silently ignored. |

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::newInstanceArgs

</div>

```
<?php
$class = new ReflectionClass('ReflectionFunction');
$instance = $class->newInstanceArgs(array('substr'));
var_dump($instance);
?>

    
```

    object(ReflectionFunction)#2 (1) {
      ["name"]=>
      string(6) "substr"
    }

        

</div>

# See Also

ReflectionClass::newInstance, ReflectionClass::newInstanceWithoutConstructor
