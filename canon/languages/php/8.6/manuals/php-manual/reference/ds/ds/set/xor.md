<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/xor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::xor

Creates a new set using values in either the current instance or in another set, but not in both

# Description

    Ds\Set Ds\Set::xor(Ds\Set $set)

Creates a new set containing values in the current instance as well as another `set`, but not in both.

`A ⊖ B = {x : x ∈ (A \ B) ∪ (B \ A)}`

# Parameters

`set`  
The other set.

# Return Values

A new set containing values in the current instance as well as another `set`, but not in both.

# See Also

[Symmetric Difference](https://en.wikipedia.org/wiki/Symmetric_difference) on Wikipedia

# Examples

<div class="example">

<div class="title">

`Ds\Set::xor` example

</div>

```
<?php
$a = new \Ds\Set([1, 2, 3]);
$b = new \Ds\Set([3, 4, 5]);

var_dump($a->xor($b));
?>

   
```

    object(Ds\Set)#3 (4) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(4)
      [3]=>
      int(5)
    }

       

</div>
