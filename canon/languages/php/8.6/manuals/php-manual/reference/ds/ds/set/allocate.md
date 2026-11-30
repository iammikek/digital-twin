<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/allocate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::allocate

Allocates enough memory for a required capacity

# Description

    void Ds\Set::allocate(int $capacity)

Allocates enough memory for a required capacity.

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

`Ds\Set::allocate` example

</div>

```
<?php
$set = new \Ds\Set();
var_dump($set->capacity());

$set->allocate(100);
var_dump($set->capacity());
?>

   
```

    int(16)
    int(128)

       

</div>
