<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/rotate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::rotate

Rotates the sequence by a given number of rotations

# Description

    void Ds\Sequence::rotate(int $rotations)

Rotates the sequence by a given number of rotations, which is equivalent to successively calling `$sequence->push($sequence->shift())` if the number of rotations is positive, or `$sequence->unshift($sequence->pop())` if negative.

# Parameters

`rotations`  
The number of times the sequence should be rotated.

# Return Values

. The sequence of the current instance will be rotated.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::rotate` example

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c", "d"]);

$sequence->rotate(1);  // "a" is shifted, then pushed.
print_r($sequence);

$sequence->rotate(2);  // "b" and "c" are both shifted, then pushed.
print_r($sequence);
?>

   
```

    (
        [0] => b
        [1] => c
        [2] => d
        [3] => a
    )
    Ds\Vector Object
    (
        [0] => d
        [1] => a
        [2] => b
        [3] => c
    )

       

</div>
