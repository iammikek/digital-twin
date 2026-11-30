<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/hashook.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::hasHook

Returns whether the property has a given hook defined

# Description

    bool ReflectionProperty::hasHook(PropertyHookType $type)

Returns whether the property has a given hook defined.

# Parameters

`PropertyHookType`  
The type of hook to check for.

# Return Values

Returns `true` if the hook is defined on this property, `false` if not.

# Examples

<div id="reflectionproperty.hashook.example.basic" class="example">

<div class="title">

ReflectionProperty::hasHook example

</div>

```
<?php
class Example
{
    public string $name { get => "Name here"; }
}

$rClass = new \ReflectionClass(Example::class);
$rProp = $rClass->getProperty('name');
var_dump($rProp->hasHook(PropertyHookType::Get));
var_dump($rProp->hasHook(PropertyHookType::Set));
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

ReflectionMethod

PropertyHookType
