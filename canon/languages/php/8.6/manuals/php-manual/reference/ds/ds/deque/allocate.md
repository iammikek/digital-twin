<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/allocate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::allocate

Allocates enough memory for a required capacity

# Description

    void Ds\Deque::allocate(int $capacity)

Ensures that enough memory is allocated for a required capacity. This removes the need to reallocate the internal buffer as values are added.

# Parameters

`capacity`  
The number of values for which capacity should be allocated.

> [!NOTE]
> Capacity will stay the same if this value is less than or equal to the current capacity.

> [!NOTE]
> Capacity will always be rounded up to the nearest power of 2.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::allocate` example

</div>

```
<?php
$deque = new \Ds\Deque();
var_dump($deque->capacity());

$deque->allocate(100);
var_dump($deque->capacity());
?>

   
```

    int(8)
    int(128)

       

</div>
