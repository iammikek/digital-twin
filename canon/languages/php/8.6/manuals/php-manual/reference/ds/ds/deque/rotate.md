<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/rotate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::rotate

Rotates the deque by a given number of rotations

# Description

    void Ds\Deque::rotate(int $rotations)

Rotates the deque by a given number of rotations, which is equivalent to successively calling `$deque->push($deque->shift())` if the number of rotations is positive, or `$deque->unshift($deque->pop())` if negative.

# Parameters

`rotations`  
The number of times the deque should be rotated.

# Return Values

. The deque of the current instance will be rotated.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::rotate` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c", "d"]);

$deque->rotate(1);  // "a" is shifted, then pushed.
print_r($deque);

$deque->rotate(2);  // "b" and "c" are both shifted, then pushed.
print_r($deque);
?>

   
```

    (
        [0] => b
        [1] => c
        [2] => d
        [3] => a
    )
    Ds\Deque Object
    (
        [0] => d
        [1] => a
        [2] => b
        [3] => c
    )

       

</div>
