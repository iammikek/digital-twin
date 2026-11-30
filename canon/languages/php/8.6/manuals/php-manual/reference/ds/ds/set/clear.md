<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::clear

Removes all values

# Description

    void Ds\Set::clear()

Removes all values from the set.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Set::clear` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);
print_r($set);

$set->clear();
print_r($set);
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
    )

       

</div>
