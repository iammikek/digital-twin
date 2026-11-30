<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/reverse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::reverse

Reverses the sequence in-place

# Description

    void Ds\Sequence::reverse()

Reverses the sequence in-place.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::reverse` example

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);
$sequence->reverse();

print_r($sequence);
?>

   
```

    Ds\Vector Object
    (
        [0] => c
        [1] => b
        [2] => a
    )

       

</div>
