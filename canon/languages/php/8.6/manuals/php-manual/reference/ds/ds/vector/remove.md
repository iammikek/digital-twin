<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::remove

Removes and returns a value by index

# Description

    mixed Ds\Vector::remove(int $index)

Removes and returns a value by index.

# Parameters

`index`  
The index of the value to remove.

# Return Values

The value that was removed.

# Errors/Exceptions

`OutOfRangeException` if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::remove` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

var_dump($vector->remove(1));
var_dump($vector->remove(0));
var_dump($vector->remove(0));
?>

   
```

    string(1) "b"
    string(1) "a"
    string(1) "c"

       

</div>
