<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/setiteratorclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::setIteratorClass

Sets the iterator classname for the ArrayObject

# Description

    void ArrayObject::setIteratorClass(string $iteratorClass)

Sets the classname of the array iterator that is used by [ArrayObject::getIterator()](#arrayobject.getiterator).

# Parameters

`iteratorClass`  
The classname of the array iterator to use when iterating over this object.

# Return Values

# Examples

<div class="example">

<div class="title">

`ArrayObject::setIteratorClass` example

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

// Set the iterator classname to the newly
$fruitsArrayObject->setIteratorClass('MyArrayIterator');
var_dump($fruitsArrayObject->getIterator());

?>

    
```

    object(MyArrayIterator)#2 (1) {
      ["storage":"ArrayIterator":private]=>
      object(ArrayObject)#1 (1) {
        ["storage":"ArrayObject":private]=>
        array(4) {
          ["lemons"]=>
          int(1)
          ["oranges"]=>
          int(4)
          ["bananas"]=>
          int(5)
          ["apples"]=>
          int(10)
        }
      }
    }

        

</div>
