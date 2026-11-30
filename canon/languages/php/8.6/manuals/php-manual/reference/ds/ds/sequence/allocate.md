<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/allocate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::allocate

Allocates enough memory for a required capacity

# Description

    void Ds\Sequence::allocate(int $capacity)

Ensures that enough memory is allocated for a required capacity. This removes the need to reallocate the internal buffer as values are added.

# Parameters

`capacity`  
The number of values for which capacity should be allocated.

> [!NOTE]
> Capacity will stay the same if this value is less than or equal to the current capacity.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::allocate` example

</div>

```
<?php
$sequence = new \Ds\Vector();
var_dump($sequence->capacity());

$vector->allocate(100);
var_dump($sequence->capacity());
?>

   
```

    int(10)
    int(100)

       

</div>
