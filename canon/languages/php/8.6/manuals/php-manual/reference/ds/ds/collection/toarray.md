<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/collection/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Collection::toArray

Converts the collection to an

array

# Description

    array Ds\Collection::toArray()

Converts the collection to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the collection.

# Examples

<div class="example">

<div class="title">

`Ds\Collection::toArray` example

</div>

```
<?php
$collection = new \Ds\Vector([1, 2, 3]);

var_dump($collection->toArray());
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
