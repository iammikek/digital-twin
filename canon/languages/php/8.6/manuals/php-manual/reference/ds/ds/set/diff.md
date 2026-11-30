<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/diff.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::diff

Creates a new set using values that aren't in another set

# Description

    Ds\Set Ds\Set::diff(Ds\Set $set)

Creates a new set using values that aren't in another set.

`A \ B = {x ∈ A | x ∉ B}`

# Parameters

`set`  
Set containing the values to exclude.

# Return Values

A new set containing all values that were not in the other `set`.

# See Also

[Complement](https://en.wikipedia.org/wiki/Complement_(set_theory)) on Wikipedia

# Examples

<div class="example">

<div class="title">

`Ds\Set::diff` example

</div>

```
<?php
$a = new \Ds\Set([1, 2, 3]);
$b = new \Ds\Set([3, 4, 5]);

var_dump($a->diff($b));
?>

   
```

    object(Ds\Set)#3 (2) {
      [0]=>
      int(1)
      [1]=>
      int(2)
    }

       

</div>
