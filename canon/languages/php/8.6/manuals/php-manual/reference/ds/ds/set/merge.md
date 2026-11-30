<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::merge

Returns the result of adding all given values to the set

# Description

    Ds\Set Ds\Set::merge(mixed $values)

Returns the result of adding all given values to the set.

# Parameters

`values`  
A `traversable` object or an `array`.

# Return Values

The result of adding all given values to the set, effectively the same as adding the values to a copy, then returning that copy.

> [!NOTE]
> The current instance won't be affected.

# Examples

<div class="example">

<div class="title">

`Ds\Set::merge` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);

var_dump($set->merge([3, 4, 5]));
var_dump($set);
?>

   
```

    object(Ds\Set)#2 (6) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
      [3]=>
      int(4)
      [4]=>
      int(5)
    }
    object(Ds\Set)#1 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
