<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::toArray

Converts the set to an

array

# Description

    array Ds\Set::toArray()

Converts the set to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the set.

# Examples

<div class="example">

<div class="title">

`Ds\Set::toArray` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);

var_dump($set->toArray());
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
