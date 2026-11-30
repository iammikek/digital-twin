<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/isinitialized.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isInitialized

Checks whether a property is initialized

# Description

    bool ReflectionProperty::isInitialized([object $object = null])

Checks whether a property is initialized.

# Parameters

`object`  
If the property is non-static an object must be provided to fetch the property from.

# Return Values

Returns `false` for typed properties prior to initialization, and for properties that have been explicitly `unset`. For all other properties `true` will be returned.

# Errors/Exceptions

Throws a `ReflectionException` if the property is inaccessible. You can make a protected or private property accessible using ReflectionProperty::setAccessible.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `object` is nullable now. |

# Examples

<div id="reflectionproperty.isinitialized.example.basic" class="example">

<div class="title">

ReflectionProperty::isInitialized example

</div>

```
<?php
class User
{
    public string $name;
}

$rp = new ReflectionProperty('User', 'name');
$user = new User;
var_dump($rp->isInitialized($user));
$user->name = 'Nikita';
var_dump($rp->isInitialized($user));
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

ReflectionProperty::hasType
