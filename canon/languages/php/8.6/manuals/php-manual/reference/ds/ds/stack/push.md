<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::push

Pushes values onto the stack

# Description

    void Ds\Stack::push(mixed $values)

Pushes `values` onto the stack.

# Parameters

`values`  
The values to push onto the stack.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Stack::push` example

</div>

```
<?php
$stack = new \Ds\Stack();

$stack->push("a");
$stack->push("b");
$stack->push("c", "d");
$stack->push(...["e", "f"]);

print_r($stack);
?>

   
```

    Ds\Stack Object
    (
        [0] => a
        [1] => b
        [2] => c
        [3] => d
        [4] => e
        [5] => f
    )

       

</div>
