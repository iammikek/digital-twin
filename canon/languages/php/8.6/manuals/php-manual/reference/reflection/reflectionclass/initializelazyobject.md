<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/initializelazyobject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::initializeLazyObject

Forces initialization of a lazy object

# Description

    object ReflectionClass::initializeLazyObject(object $object)

Forces initialization of the specified `object`. This method has no effect if the object is not lazy or has already been initialized. Otherwise, initialization proceeds as described in the [Initialization Sequence](#language.oop5.lazy-objects.initialization-sequence).

> [!NOTE]
> In most cases, calling this method is unnecessary, as lazy objects initialize themselves automatically when their state is observed or modified.

# Parameters

`object`  
The object to initialize.

# Return Values

If `object` is a lazy proxy, returns its real instance. Otherwise, returns `object` itself.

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

var_dump($object);

$reflector->initializeLazyObject($object);

var_dump($object);
?>

   
```

    lazy ghost object(Example)#3 (0) {
      ["prop"]=>
      uninitialized(int)
    }
    Initializer called
    object(Example)#3 (1) {
      ["prop"]=>
      int(1)
    }

       

</div>

# See Also

Lazy objects

ReflectionClass::newLazyGhost

ReflectionClass::markLazyObjectAsInitialized

ReflectionClass::isUninitializedLazyObject
