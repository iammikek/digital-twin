<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/getflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::getFlags

Gets the behavior flags

# Description

    int ArrayObject::getFlags()

Gets the behavior flags of the `ArrayObject`. See the [ArrayObject::setFlags](#arrayobject.setflags) method for a list of the available flags.

# Parameters

# Return Values

Returns the behavior flags of the ArrayObject.

# Examples

<div class="example">

<div class="title">

`ArrayObject::getFlags` example

</div>

```
<?php
// Array of available fruits
$fruits = array("lemons" => 1, "oranges" => 4, "bananas" => 5, "apples" => 10);

$fruitsArrayObject = new ArrayObject($fruits);

// Get the current flags
$flags = $fruitsArrayObject->getFlags();
var_dump($flags);

// Set new flags
$fruitsArrayObject->setFlags(ArrayObject::ARRAY_AS_PROPS);

// Get the new flags
$flags = $fruitsArrayObject->getFlags();
var_dump($flags);
?>

    
```

    int(0)
    int(2)

        

</div>

# See Also

ArrayObject::setFlags
