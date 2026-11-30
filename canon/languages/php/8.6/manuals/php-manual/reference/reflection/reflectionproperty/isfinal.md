<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/isfinal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isFinal

Determines if this property is final or not

# Description

    bool ReflectionProperty::isFinal()

Returns whether the property is [`final`](#language.oop5.final). If the property is marked `private(set)`, then it will also be implicitly `final`.

# Parameters

# Return Values

Returns `true` if the property is explicitly marked `final`, or if it is implicitly `final` due to being `private(set)`. Returns `false` otherwise.

# Examples

<div id="reflectionproperty.isfinal.example.basic" class="example">

<div class="title">

ReflectionProperty::isFinal example

</div>

```
<?php
class Example
{
    public string $name;

    final protected int $age;

    public private(set) string $job;
}

$rClass = new \ReflectionClass(Example::class);

var_dump($rClass->getProperty('name')->isFinal());
var_dump($rClass->getProperty('age')->isFinal());
var_dump($rClass->getProperty('job')->isFinal());
?>

   
```

    bool(false)
    bool(true)
    bool(true)

       

</div>

# See Also

final

class elements

Asymmetric property visibility
