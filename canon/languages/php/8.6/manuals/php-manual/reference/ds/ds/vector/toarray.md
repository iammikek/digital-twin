<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::toArray

Converts the vector to an

array

# Description

    array Ds\Vector::toArray()

Converts the vector to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the vector.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::toArray` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);

var_dump($vector->toArray());
?>

   
```

    array(3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
