<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::push

Adds values to the end of the sequence

# Description

    void Ds\Sequence::push(mixed $values)

Adds values to the end of the sequence.

# Parameters

`values`  
The values to add.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::push` example

</div>

```
<?php
$sequence = new \Ds\Vector();

$sequence->push("a");
$sequence->push("b");
$sequence->push("c", "d");
$sequence->push(...["e", "f"]);

print_r($sequence);
?>

   
```

    Ds\Vector Object
    (
        [0] => a
        [1] => b
        [2] => c
        [3] => d
        [4] => e
        [5] => f
    )

       

</div>
