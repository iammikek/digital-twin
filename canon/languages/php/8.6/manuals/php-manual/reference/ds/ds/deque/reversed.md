<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/reversed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::reversed

Returns a reversed copy

# Description

    Ds\Deque Ds\Deque::reversed()

Returns a reversed copy of the deque.

# Parameters

# Return Values

A reversed copy of the deque.

> [!NOTE]
> The current instance is not affected.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::reversed` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

print_r($deque->reversed());
print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => c
        [1] => b
        [2] => a
    )
    Ds\Deque Object
    (
        [0] => a
        [1] => b
        [2] => c
    )

       

</div>
