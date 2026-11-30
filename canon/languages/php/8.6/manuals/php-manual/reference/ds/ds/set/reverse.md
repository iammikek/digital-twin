<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/reverse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::reverse

Reverses the set in-place

# Description

    void Ds\Set::reverse()

Reverses the set in-place.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Set::reverse` example

</div>

```
<?php
$set = new \Ds\Set(["a", "b", "c"]);
$set->reverse();

print_r($set);
?>

   
```

    Ds\Set Object
    (
        [0] => c
        [1] => b
        [2] => a
    )

       

</div>
