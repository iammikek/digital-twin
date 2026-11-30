<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/allocate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::allocate

Allocates enough memory for a required capacity

# Description

    void Ds\Stack::allocate(int $capacity)

Ensures that enough memory is allocated for a required capacity. This removes the need to reallocate the internal buffer as values are added.

# Parameters

`capacity`  
The number of values for which capacity should be allocated.

> [!NOTE]
> Capacity will stay the same if this value is less than or equal to the current capacity.

# Return Values
