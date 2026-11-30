<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/isdynamic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isDynamic

Checks if property is a dynamic property

# Description

    bool ReflectionProperty::isDynamic()

Checks whether the property was declared at run-time, or whether the property was declared at compile-time.

# Parameters

# Return Values

`true` if the property was declared at run-time, or `false` if it was created at compile-time.

# Examples

<div class="example">

<div class="title">

ReflectionProperty::isDynamic example

</div>

```
<?php

#[\AllowDynamicProperties]
class Foo {
    public $bar;
}

$o = new Foo();
$o->bar = 42;
$o->baz = 42;

$ro = new ReflectionObject($o);
var_dump($ro->getProperty('bar')->isDynamic());
var_dump($ro->getProperty('baz')->isDynamic());
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

ReflectionProperty::getValue
