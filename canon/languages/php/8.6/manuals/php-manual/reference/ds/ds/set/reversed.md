<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/reversed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::reversed

Returns a reversed copy

# Description

    Ds\Set Ds\Set::reversed()

Returns a reversed copy of the set.

# Parameters

# Return Values

A reversed copy of the set.

> [!NOTE]
> The current instance is not affected.

# Examples

<div class="example">

<div class="title">

`Ds\Set::reversed` example

</div>

```
<?php
$set = new \Ds\Set(["a", "b", "c"]);

print_r($set->reversed());
print_r($set);
?>

   
```

    Ds\Set Object
    (
        [0] => c
        [1] => b
        [2] => a
    )
    Ds\Set Object
    (
        [0] => a
        [1] => b
        [2] => c
    )

       

</div>
