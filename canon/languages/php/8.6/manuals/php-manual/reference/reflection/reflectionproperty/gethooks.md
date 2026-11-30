<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/gethooks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getHooks

Returns an array of all hooks on this property

# Description

    array ReflectionProperty::getHooks()

Returns a list of all hooks on this property.

# Parameters

# Return Values

An array of `ReflectionMethod` objects keyed by the hook they are for. For example, a property with both `get` and `set` hooks will return a 2 element array with string keys `get` and `set`, each of which are a `ReflectionMethod` object. The order in which they are returned is explicitly undefined. If no hooks are defined, an empty array is returned.

# Examples

<div id="reflectionproperty.gethooks.example.basic" class="example">

<div class="title">

ReflectionProperty::getHooks example

</div>

```
<?php
class Example
{
    public string $name { get => "Name here"; }

    public int $count;
}

$rClass = new \ReflectionClass(Example::class);

$rProp = $rClass->getProperty('name');
var_dump($rProp->getHooks());

$rProp = $rClass->getProperty('count');
var_dump($rProp->getHooks());
?>

   
```

    array(1) {
      ["get"]=>
      object(ReflectionMethod)#3 (2) {
        ["name"]=>
        string(10) "$name::get"
        ["class"]=>
        string(7) "Example"
      }
    }
    array(0) {
    }

       

</div>

# See Also

ReflectionMethod

ReflectionProperty::hasHooks
