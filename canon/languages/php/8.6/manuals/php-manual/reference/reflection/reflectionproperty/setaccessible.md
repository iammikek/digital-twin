<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/setaccessible.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::setAccessible

Set property accessibility

# Description

    void ReflectionProperty::setAccessible(bool $accessible)

Enables access to a protected or private property via the ReflectionProperty::getValue and ReflectionProperty::setValue methods.

> [!NOTE]
> As of PHP 8.1.0, calling this method has no effect; all properties are accessible by default.

# Parameters

`accessible`  
`true` to allow accessibility, or `false`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | This method has been deprecated, as it no longer has an effect. |
| 8.1.0 | Calling this method has no effect; all properties are accessible by default. |

# Examples

<div class="example">

<div class="title">

Simple Class definition

</div>

```
<?php
class MyClass
{
    private $foo = 'bar';
}

$property = new ReflectionProperty("MyClass", "foo");
$property->setAccessible(true);

$obj = new MyClass();
echo $property->getValue($obj);
echo $obj->foo;
?>

   
```

    bar
    Fatal error: Uncaught Error: Cannot access private property MyClass::$foo in /in/WJqTv:12

       

</div>

# See Also

ReflectionProperty::isPrivate, ReflectionProperty::isProtected
