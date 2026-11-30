<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/setaccessible.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::setAccessible

Set method accessibility

# Description

    void ReflectionMethod::setAccessible(bool $accessible)

Enables invoking of a protected or private method via the ReflectionMethod::invoke method.

> [!NOTE]
> As of PHP 8.1.0, calling this method has no effect; all methods are invokable by default.

# Parameters

`accessible`  
`true` to allow accessibility, or `false`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | This method has been deprecated, as it no longer has an effect. |
| 8.1.0 | Calling this method has no effect; all methods are invokable by default. |

# Examples

<div class="example">

<div class="title">

Simple Class definition

</div>

```
<?php
class MyClass
{
    private function foo()
    {
        return 'bar';
    }
}

$method = new ReflectionMethod("MyClass", "foo");
$method->setAccessible(true);

$obj = new MyClass();
echo $method->invoke($obj);
echo $obj->foo();
?>

   
```

    bar
    Fatal error: Uncaught Error: Call to private method MyClass::foo() from global scope in /in/qdaZS:16

       

</div>

# See Also

ReflectionMethod::isPrivate, ReflectionMethod::isProtected
