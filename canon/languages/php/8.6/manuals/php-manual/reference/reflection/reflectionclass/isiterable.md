<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isiterable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isIterable

Check whether this class is iterable

# Description

    bool ReflectionClass::isIterable()

Check whether this class is iterable (i.e. can be used inside [`foreach`](#control-structures.foreach)).

# Parameters

# Return Values

Returns `true` if the class is iterable or `false` otherwise.

# Examples

<div class="example">

<div class="title">

Basic ReflectionClass::isIterable Usage

</div>

```
<?php

class IteratorClass implements Iterator
{
    public function __construct() {}

    public function key(): mixed {}

    public function current(): mixed {}

    public function next(): void {}

    public function valid(): bool {}

    public function rewind(): void {}
}

class DerivedClass extends IteratorClass {}

class NonIterator {}

function dump_iterable($class)
{
    $reflection = new ReflectionClass($class);
    var_dump($reflection->isIterable());
}

$classes = ["ArrayObject", "IteratorClass", "DerivedClass", "NonIterator",];

foreach ($classes as $class) {
    echo "Is $class iterable? ";
    dump_iterable($class);
}
?>

    
```

    Is ArrayObject iterable? bool(true)
    Is IteratorClass iterable? bool(true)
    Is DerivedClass iterable? bool(true)
    Is NonIterator iterable? bool(false)

        

</div>

# See Also

ReflectionClass::\_\_construct
