<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getType

Gets a property's type

# Description

    ReflectionType ReflectionProperty::getType()

Gets the associated type of a property.

# Parameters

# Return Values

Returns a `ReflectionType` if the property has a type, and `null` otherwise.

# Examples

<div id="reflectionproperty.gettype.example.basic" class="example">

<div class="title">

ReflectionProperty::getType example

</div>

```
<?php
class User
{
    public string $name;
}

$rp = new ReflectionProperty('User', 'name');
echo $rp->getType()->getName();
?>

   
```

    string

       

</div>

# See Also

ReflectionProperty::hasType

ReflectionProperty::isInitialized
