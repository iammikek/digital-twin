<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/ispromoted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isPromoted

Checks if property is promoted

# Description

    bool ReflectionProperty::isPromoted()

Checks whether the property is [promoted](#language.oop5.decon.constructor.promotion)

# Parameters

# Return Values

`true` if the property is promoted, `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionProperty::isPromoted example

</div>

```
<?php
class Foo {
    public $baz;

    public function __construct(public $bar) {}
}

$o = new Foo(42);
$o->baz = 42;

$ro = new ReflectionObject($o);
var_dump($ro->getProperty('bar')->isPromoted());
var_dump($ro->getProperty('baz')->isPromoted());
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

ReflectionProperty::isDefault, ReflectionProperty::isInitialized, ReflectionProperty::getValue
