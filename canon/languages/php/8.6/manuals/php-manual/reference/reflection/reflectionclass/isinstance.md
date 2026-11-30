<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isinstance.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isInstance

Checks class for instance

# Description

    bool ReflectionClass::isInstance(object $object)

Checks if an object is an instance of a class.

# Parameters

`object`  
The object being compared to.

# Return Values

Returns `true` if the object is an instance of the class, or `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionClass::isInstance related examples

</div>

```
<?php

class Foo {}

$object = new Foo();

$reflection = new ReflectionClass('Foo');

if ($reflection->isInstance($object)) {
    echo "Yes\n";
}

// Equivalent to
if ($object instanceof Foo) {
    echo "Yes\n";
}

// Equivalent to
if (is_a($object, 'Foo')) {
    echo "Yes";
}
?>

    
```

    Yes
    Yes
    Yes

        

</div>

# See Also

ReflectionClass::isInterface, [Type operators (instanceof)](#language.operators.type), [Object Interfaces](#language.oop5.interfaces), `is_a`
