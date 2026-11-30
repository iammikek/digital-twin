<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/hashooks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::hasHooks

Returns whether the property has any hooks defined

# Description

    bool ReflectionProperty::hasHooks()

Returns whether the property has any hooks defined.

# Parameters

# Return Values

Returns `true` if the property has at least one hook defined, `false` otherwise.

# Examples

<div id="reflectionproperty.hashooks.example.basic" class="example">

<div class="title">

ReflectionProperty::hasHooks example

</div>

```
<?php
class Example
{
    public string $name { get => "Name here"; }

    public string $none;
}

$rClass = new \ReflectionClass(Example::class);
var_dump($rClass->getProperty('name')->hasHooks());
var_dump($rClass->getProperty('none')->hasHooks());
?>

   
```

    bool(true)
    bool(false)

       

</div>

# Notes

> [!NOTE]
> This method is equivalent to checking ReflectionProperty::getHooks against an empty array.

# See Also

ReflectionProperty::getHooks
