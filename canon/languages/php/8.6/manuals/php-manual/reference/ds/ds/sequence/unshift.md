<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/unshift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::unshift

Adds values to the front of the sequence

# Description

    void Ds\Sequence::unshift([mixed $values])

Adds values to the front of the sequence, moving all the current values forward to make room for the new values.

# Parameters

`values`  
The values to add to the front of the sequence.

> [!NOTE]
> Multiple values will be added in the same order that they are passed.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::unshift` example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2, 3]);

$sequence->unshift("a");
$sequence->unshift("b", "c");

print_r($sequence);
?>

   
```

    Ds\Vector Object
    (
        [0] => b
        [1] => c
        [2] => a
        [3] => 1
        [4] => 2
        [5] => 3
    )

       

</div>
