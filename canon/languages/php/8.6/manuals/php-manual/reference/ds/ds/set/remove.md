<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::remove

Removes all given values from the set

# Description

    void Ds\Set::remove(mixed $values)

Removes all given `values` from the set, ignoring any that are not in the set.

# Parameters

`values`  
The values to remove.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Set::remove` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3, 4, 5]);

$set->remove(1);            // Remove 1
$set->remove(1, 2);         // Can't find 1, but remove 2
$set->remove(...[3, 4]);    // Remove 3 and 4

var_dump($set);
?>

   
```

    object(Ds\Set)#1 (1) {
      [0]=>
      int(5)
    }

       

</div>
