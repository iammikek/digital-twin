<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isuninitializedlazyobject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isUninitializedLazyObject

Checks if an object is lazy and uninitialized

# Description

    bool ReflectionClass::isUninitializedLazyObject(object $object)

Checks if an object is lazy and uninitialized.

# Parameters

`object`  
The object to check.

# Return Values

Returns `true` if `object` is an uninitialized lazy object, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Basic usage

</div>

```
<?php
class Example
{
    public function __construct(public int $prop) {
    }
}

$reflector = new ReflectionClass(Example::class);

$object = $reflector->newLazyGhost(function ($object) {
    echo "Initializer called\n";
    $object->__construct(1);
});

var_dump($reflector->isUninitializedLazyObject($object));

var_dump($object->prop);

var_dump($reflector->isUninitializedLazyObject($object));
?>

   
```

    bool(true)
    Initializer called
    int(1)
    bool(false)

       

</div>

# See Also

Lazy objects

ReflectionClass::newLazyGhost

ReflectionClass::markLazyObjectAsInitialized

ReflectionClass::initializeLazyObject
