<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/iswritable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isWritable

Checks whether a property can be written from a given scope

# Description

    bool ReflectionProperty::isWritable(string $scope, [object $object = null])

Checks whether writing to the property from the given `scope` would be allowed. The visibility of the property, including its [asymmetric visibility](#language.oop5.visibility-members-aviz), its [hooks](#language.oop5.property-hooks), the [\_\_set()](#object.set) magic method and, if an `object` is given, the state of a [readonly property](#language.oop5.properties.readonly-properties) on that object are taken into account.

> [!NOTE]
> A return value of `true` does not guarantee that writing to the property succeeds. For example, a `set` hook or [\_\_set()](#object.set) may still throw an exception, and the type of the assigned value is not considered.

# Parameters

`scope`  
The name of the class from which the property would be written, or `null` for the global scope, that is, code outside of any class. Use `static::class` to check from the scope of the calling code, if inside a class.

`object`  
The object on which the property would be written. If `null`, only the declaration of the property is considered. Must be `null` for static properties.

# Return Values

Returns `false` if the visibility or [set visibility](#language.oop5.visibility-members-aviz) of the property does not allow writing from `scope`, if it is a [virtual property](#language.oop5.property-hooks.virtual) without a `set` hook, or if `object` is given and the readonly property is already initialized on it. Otherwise `true` is returned.

However, if the class defines [\_\_set()](#object.set), `true` is returned for a non-static property that is not visible from `scope`.

# Errors/Exceptions

Throws a ReflectionException if `object` is given for a static property, or if `object` is not an instance of the class the property was declared in.

Throws an Error if `scope` is not the name of an existing class.

# Examples

<div id="reflectionproperty.iswritable.example.basic" class="example">

<div class="title">

ReflectionProperty::isWritable example

</div>

```
<?php
class User
{
    public readonly string $name;

    public function setName(string $name): void
    {
        $this->name = $name;
    }
}

$reflectionProperty = new ReflectionProperty(User::class, 'name');
$user = new User();

// Readonly properties can only be written from inside the class
var_dump($reflectionProperty->isWritable(null, $user));

// The property is not initialized yet
var_dump($reflectionProperty->isWritable(User::class, $user));

$user->setName('Alice');
var_dump($reflectionProperty->isWritable(User::class, $user));

// Without an object, only the declaration of the property is considered
var_dump($reflectionProperty->isWritable(User::class));

   
```

    bool(false)
    bool(true)
    bool(false)
    bool(true)

       

</div>

# Notes

> [!NOTE]
> If `object` is an uninitialized [lazy object](#language.oop5.lazy-objects), calling this method on a readonly property may trigger its initialization.

# See Also

ReflectionProperty::isReadable

ReflectionProperty::isReadOnly

ReflectionProperty::isPrivateSet

ReflectionProperty::isProtectedSet
