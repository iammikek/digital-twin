<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/gethook.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getHook

Returns a reflection object for a specified hook

# Description

    ReflectionMethod ReflectionProperty::getHook(PropertyHookType $type)

Gets the reflection of the property's hook, if any.

# Parameters

`PropertyHookType`  
The type of hook to request.

# Return Values

If the requested hook is defined, a `ReflectionMethod` instance will be returned. If not, the method will return `null`

# Examples

<div id="reflectionproperty.gethook.example.basic" class="example">

<div class="title">

ReflectionProperty::getHook example

</div>

```
<?php
class Example
{
    public string $name { get => "Name here"; }
}

$rClass = new \ReflectionClass(Example::class);
$rProp = $rClass->getProperty('name');
var_dump($rProp->getHook(PropertyHookType::Get));
var_dump($rProp->getHook(PropertyHookType::Set));
?>

   
```

    object(ReflectionMethod)#4 (2) {
      ["name"]=>
      string(10) "$name::get"
      ["class"]=>
      string(7) "Example"
    }
    NULL

       

</div>

# See Also

ReflectionMethod

PropertyHookType
