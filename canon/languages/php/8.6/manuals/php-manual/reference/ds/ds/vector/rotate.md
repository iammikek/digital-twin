<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/rotate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::rotate

Rotates the vector by a given number of rotations

# Description

    void Ds\Vector::rotate(int $rotations)

Rotates the vector by a given number of rotations, which is equivalent to successively calling `$vector->push($vector->shift())` if the number of rotations is positive, or `$vector->unshift($vector->pop())` if negative.

# Parameters

`rotations`  
The number of times the vector should be rotated.

# Return Values

. The vector of the current instance will be rotated.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::rotate` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c", "d"]);

$vector->rotate(1);  // "a" is shifted, then pushed.
print_r($vector);

$vector->rotate(2);  // "b" and "c" are both shifted, then pushed.
print_r($vector);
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
