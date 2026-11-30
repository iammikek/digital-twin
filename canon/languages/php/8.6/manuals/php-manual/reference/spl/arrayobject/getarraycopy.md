<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/getarraycopy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::getArrayCopy

Creates a copy of the ArrayObject

# Description

    array ArrayObject::getArrayCopy()

Exports the `ArrayObject` to an array.

# Parameters

# Return Values

Returns a copy of the array. When the `ArrayObject` refers to an object, an array of the properties of that object will be returned.

# Examples

<div class="example">

<div class="title">

`ArrayObject::getArrayCopy` example

</div>

```
<?php
// Array of available fruits
$fruits = array("lemons" => 1, "oranges" => 4, "bananas" => 5, "apples" => 10);

$fruitsArrayObject = new ArrayObject($fruits);
$fruitsArrayObject['pears'] = 4;

// create a copy of the array
$copy = $fruitsArrayObject->getArrayCopy();
var_dump($copy);

?>

    
```

    array(5) {
      ["lemons"]=>
      int(1)
      ["oranges"]=>
      int(4)
      ["bananas"]=>
      int(5)
      ["apples"]=>
      int(10)
      ["pears"]=>
      int(4)
    }

        

</div>
