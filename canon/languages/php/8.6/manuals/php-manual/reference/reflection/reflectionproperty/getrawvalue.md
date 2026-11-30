<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/getrawvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getRawValue

Returns the value of a property, bypassing a get hook if defined

# Description

    mixed ReflectionProperty::getRawValue(object $object)

Returns the value of a property, bypassing a `get` hook if defined.

# Parameters

`object`  
The object from which to retrieve a value.

# Return Values

The stored value of the property, bypassing a `get` hook if defined.

# Errors/Exceptions

If the property is virtual, an `Error` will be thrown, as there is no raw value to retrieve.

# Examples

<div id="reflectionproperty.getrawvalue.example.basic" class="example">

<div class="title">

ReflectionProperty::getRawValue example

</div>

```
<?php

class Example
{
    public string $tag {
        get => strtolower($this->tag);
    }
}

$example = new Example();
$example->tag = 'PHP';

$rClass = new \ReflectionClass(Example::class);
$rProp = $rClass->getProperty('tag');

// These would go through the get hook, so would produce "php"
echo $example->tag, PHP_EOL;
echo $rProp->getValue($example), PHP_EOL;

// But this would bypass the hook and produce "PHP"
echo $rProp->getRawValue($example);

?>

   
```

    php
    php
    PHP

       

</div>

# See Also

Asymmetric property visibility
