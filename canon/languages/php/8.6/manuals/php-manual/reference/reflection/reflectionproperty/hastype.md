<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/hastype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::hasType

Checks if property has a type

# Description

    bool ReflectionProperty::hasType()

Checks if the property has a type associated with it.

# Parameters

# Return Values

`true` if a type is specified, `false` otherwise.

# Examples

<div id="reflectionproperty.hastype.example.basic" class="example">

<div class="title">

ReflectionProperty::hasType example

</div>

```
<?php
class User
{
    public string $name;
}

$rp = new ReflectionProperty('User', 'name');
var_dump($rp->hasType());
?>

   
```

    bool(true)

       

</div>

# See Also

ReflectionProperty::getType

ReflectionProperty::isInitialized
