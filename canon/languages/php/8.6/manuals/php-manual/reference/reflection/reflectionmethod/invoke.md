<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/invoke.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::invoke

Invoke

# Description

    mixed ReflectionMethod::invoke(object $object, mixed $args)

Invokes a reflected method.

# Parameters

`object`  
The object to invoke the method on. For static methods, pass `null` to this parameter.

`args`  
Zero or more parameters to be passed to the method. It accepts a variable number of parameters which are passed to the method.

# Return Values

Returns the method result.

# Errors/Exceptions

A `ReflectionException` if the `object` parameter does not contain an instance of the class that this method was declared in.

A `ReflectionException` if the method invocation failed.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::invoke example

</div>

```
<?php
class HelloWorld {

    public function sayHelloTo($name) {
        return 'Hello ' . $name;
    }

}

$reflectionMethod = new ReflectionMethod('HelloWorld', 'sayHelloTo');
echo $reflectionMethod->invoke(new HelloWorld(), 'Mike');
?>

    
```

    Hello Mike

        

</div>

# Notes

> [!NOTE]
> ReflectionMethod::invoke cannot be used when reference parameters are expected. ReflectionMethod::invokeArgs has to be used instead (passing references in the argument list).

# See Also

ReflectionMethod::invokeArgs, [\_\_invoke()](#object.invoke), `call_user_func`
