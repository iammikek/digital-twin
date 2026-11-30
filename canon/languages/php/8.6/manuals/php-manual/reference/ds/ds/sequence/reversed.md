<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/reversed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::reversed

Returns a reversed copy

# Description

    Ds\Sequence Ds\Sequence::reversed()

Returns a reversed copy of the sequence.

# Parameters

# Return Values

A reversed copy of the sequence.

> [!NOTE]
> The current instance is not affected.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::reversed` example

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);

print_r($sequence->reversed());
print_r($sequence);
?>

   
```

    Ds\Vector Object
    (
        [0] => c
        [1] => b
        [2] => a
    )
    Ds\Vector Object
    (
        [0] => a
        [1] => b
        [2] => c
    )

       

</div>
