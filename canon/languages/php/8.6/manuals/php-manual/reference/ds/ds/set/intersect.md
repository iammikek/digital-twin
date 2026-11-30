<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/intersect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::intersect

Creates a new set by intersecting values with another set

# Description

    Ds\Set Ds\Set::intersect(Ds\Set $set)

Creates a new set using values common to both the current instance and another `set`. In other words, returns a copy of the current instance with all values removed that are not in the other `set`.

`A ∩ B = {x : x ∈ A ∧ x ∈ B}`

# Parameters

`set`  
The other set.

# Return Values

The intersection of the current instance and another `set`.

# See Also

[Intersection](https://en.wikipedia.org/wiki/Intersection_(set_theory)) on Wikipedia

# Examples

<div class="example">

<div class="title">

`Ds\Set::intersect` example

</div>

```
<?php
$a = new \Ds\Set([1, 2, 3]);
$b = new \Ds\Set([3, 4, 5]);

var_dump($a->intersect($b));
?>

   
```

    object(Ds\Set)#3 (1) {
      [0]=>
      int(3)
    }

       

</div>
