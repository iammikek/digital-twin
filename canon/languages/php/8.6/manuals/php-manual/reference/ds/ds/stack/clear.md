<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::clear

Removes all values

# Description

    void Ds\Stack::clear()

Removes all values from the stack.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Stack::clear` example

</div>

```
<?php
$stack = new \Ds\Stack([1, 2, 3]);
print_r($stack);

$stack->clear();
print_r($stack);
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
    )

       

</div>
