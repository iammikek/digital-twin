<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/invokeargs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::invokeArgs

Invoke args

# Description

    mixed ReflectionMethod::invokeArgs(object $object, array $args)

Invokes the reflected method and pass its arguments as array.

# Parameters

`object`  
The object to invoke the method on. In case of static methods, you can pass `null` to this parameter.

`args`  
The parameters to be passed to the method, as an `array`.

If the keys of `args` are all numeric, the keys are ignored and each element is passed to the method as a positional argument, in order.

If any keys of `args` are strings, those elements are passed to the method as named arguments, with the name given by the key.

An Error is thrown if a numeric key in `args` appears after a string key, or if a string key does not match the name of any parameter of the method.

# Return Values

Returns the method result.

# Errors/Exceptions

A `ReflectionException` if the `object` parameter does not contain an instance of the class that this method was declared in.

A `ReflectionException` if the method invocation failed.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `args` keys will now be interpreted as parameter names, instead of being silently ignored. |

# Examples

<div class="example">

<div class="title">

ReflectionMethod::invokeArgs example

</div>

```
<?php
class HelloWorld {

    public function sayHelloTo($name) {
        return 'Hello ' . $name;
    }

}

$reflectionMethod = new ReflectionMethod('HelloWorld', 'sayHelloTo');
echo $reflectionMethod->invokeArgs(new HelloWorld(), array('Mike'));
?>

    
```

    Hello Mike

        

</div>

# Notes

> [!NOTE]

# See Also

ReflectionMethod::invoke, [\_\_invoke()](#object.invoke), `call_user_func_array`
