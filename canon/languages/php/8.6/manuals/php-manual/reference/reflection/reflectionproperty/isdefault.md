<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/isdefault.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isDefault

Checks if property is a default property

# Description

    bool ReflectionProperty::isDefault()

Checks whether the property was declared at compile-time, or whether the property was dynamically declared at run-time.

# Parameters

# Return Values

`true` if the property was declared at compile-time, or `false` if it was created at run-time.

# Examples

<div class="example">

<div class="title">

ReflectionProperty::isDefault example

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
var_dump($ro->getProperty('bar')->isDefault());
var_dump($ro->getProperty('baz')->isDefault());
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

ReflectionProperty::getValue
