<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::offsetSet

Sets a new value at a specified index

# Description

    void SplFixedArray::offsetSet(int $index, mixed $value)

Sets the value at the specified `index` to `value`.

# Parameters

`index`  
The index being set.

`value`  
The new value for the `index`.

# Return Values

# Errors/Exceptions

Throws `RuntimeException` when `index` is outside the defined size of the array or when `index` cannot be parsed as an integer.
