<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::copy

Returns a shallow copy of the set

# Description

    Ds\Set Ds\Set::copy()

Returns a shallow copy of the set.

# Parameters

# Return Values

Returns a shallow copy of the set.

# Examples

<div class="example">

<div class="title">

`Ds\Set::copy` example

</div>

```
<?php
$a = new \Ds\Set([1, 2, 3]);
$b = $a->copy();

// Updating the copy doesn't affect the original
$b->add(4);

print_r($a);
print_r($b);
?>

   
```

    Ds\Set Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Set Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
        [3] => 4
    )

       

</div>
