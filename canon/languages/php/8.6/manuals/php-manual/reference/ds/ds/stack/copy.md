<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::copy

Returns a shallow copy of the stack

# Description

    Ds\Stack Ds\Stack::copy()

Returns a shallow copy of the stack.

# Parameters

# Return Values

Returns a shallow copy of the stack.

# Examples

<div class="example">

<div class="title">

`Ds\Stack::copy` example

</div>

```
<?php
$a = new \Ds\Stack([1, 2, 3]);
$b = $a->copy();

// Updating the copy doesn't affect the original
$b->push(4);

print_r($a);
print_r($b);
?>

   
```

    Ds\Stack Object
    (
        [0] => 3
        [1] => 2
        [2] => 1
    )
    Ds\Stack Object
    (
        [0] => 4
        [1] => 3
        [2] => 2
        [3] => 1
    )

       

</div>
