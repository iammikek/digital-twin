<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/getiteratorclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::getIteratorClass

Gets the iterator classname for the ArrayObject

# Description

    string ArrayObject::getIteratorClass()

Gets the class name of the array iterator that is used by [ArrayObject::getIterator()](#arrayobject.getiterator).

# Parameters

# Return Values

Returns the iterator class name that is used to iterate over this object.

# Examples

<div class="example">

<div class="title">

`ArrayObject::getIteratorClass` example

</div>

```
<?php
// Custom ArrayIterator (inherits from ArrayIterator)
class MyArrayIterator extends ArrayIterator {
    // custom implementation
}

// Array of available fruits
$fruits = array("lemons" => 1, "oranges" => 4, "bananas" => 5, "apples" => 10);

$fruitsArrayObject = new ArrayObject($fruits);

// Get the current class name
$className = $fruitsArrayObject->getIteratorClass();
var_dump($className);

// Set new classname
$fruitsArrayObject->setIteratorClass('MyArrayIterator');

// Get the new iterator classname
$className = $fruitsArrayObject->getIteratorClass();
var_dump($className);
?>

    
```

    string(13) "ArrayIterator"
    string(15) "MyArrayIterator"

        

</div>

# See Also

The [ArrayObject::setIteratorClass](#arrayobject.setiteratorclass) method
