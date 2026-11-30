<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/union.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::union

Creates a new set using values from the current instance and another set

# Description

    Ds\Set Ds\Set::union(Ds\Set $set)

Creates a new set that contains the values of the current instance as well as the values of another `set`.

`A ∪ B = {x: x ∈ A ∨ x ∈ B}`

# Parameters

`set`  
The other set, to combine with the current instance.

# Return Values

A new set containing all the values of the current instance as well as another `set`.

# See Also

[Union](https://en.wikipedia.org/wiki/Union_(set_theory)) on Wikipedia

# Examples

<div class="example">

<div class="title">

`Ds\Set::union` example

</div>

```
<?php
$a = new \Ds\Set([1, 2, 3]);
$b = new \Ds\Set([3, 4, 5]);

var_dump($a->union($b));
?>

   
```

    object(Ds\Set)#3 (5) {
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

       

</div>
