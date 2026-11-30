<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/isreadable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isReadable

Checks whether a property can be read from a given scope

# Description

    bool ReflectionProperty::isReadable(string $scope, [object $object = null])

Checks whether reading the property from the given `scope` would be allowed. The visibility of the property, its [hooks](#language.oop5.property-hooks), the [\_\_get()](#object.get) and [\_\_isset()](#object.isset) magic methods and, if an `object` is given, the state of the property on that object are taken into account.

> [!NOTE]
> A return value of `true` does not guarantee that reading the property succeeds. For example, a `get` hook or [\_\_get()](#object.get) may still throw an exception.

# Parameters

`scope`  
The name of the class from which the property would be read, or `null` for the global scope, that is, code outside of any class. Use `static::class` to check from the scope of the calling code, if inside a class.

`object`  
The object on which the property would be read. If `null`, only the declaration of the property is considered. Must be `null` for static properties.

# Return Values

Returns `false` if the property is not visible from `scope`, if it is a [virtual property](#language.oop5.property-hooks.virtual) without a `get` hook, or if it is uninitialized. Otherwise `true` is returned.

However, if the class defines [\_\_get()](#object.get), `true` is returned for a non-static property that is not visible from `scope` or does not exist on `object`. If `object` is given and the class also defines [\_\_isset()](#object.isset), the result of calling [\_\_isset()](#object.isset) is returned instead.

# Errors/Exceptions

Throws a ReflectionException if `object` is given for a static property, or if `object` is not an instance of the class the property was declared in.

Throws an Error if `scope` is not the name of an existing class.

# Examples

<div id="reflectionproperty.isreadable.example.basic" class="example">

<div class="title">

ReflectionProperty::isReadable example

</div>

```
<?php
class User
{
    public string $name;
    private string $password = 'secret';
}

$user = new User();

$nameProperty = new ReflectionProperty(User::class, 'name');

// Without an object, only the declaration of the property is considered
var_dump($nameProperty->isReadable(null));

// The property is not initialized yet
var_dump($nameProperty->isReadable(null, $user));

$user->name = 'Alice';
var_dump($nameProperty->isReadable(null, $user));

$passwordProperty = new ReflectionProperty(User::class, 'password');

// Private properties can only be read from inside the class
var_dump($passwordProperty->isReadable(null));
var_dump($passwordProperty->isReadable(User::class));

   
```

    bool(true)
    bool(false)
    bool(true)
    bool(false)
    bool(true)

       

</div>

# Notes

> [!NOTE]
> If `object` is an uninitialized [lazy object](#language.oop5.lazy-objects), calling this method may trigger its initialization.

# See Also

ReflectionProperty::isWritable

ReflectionProperty::isInitialized

ReflectionProperty::hasHook

Property overloading
