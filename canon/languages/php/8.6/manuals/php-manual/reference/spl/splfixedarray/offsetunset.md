<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::offsetUnset

Unsets the value at the specified \$index

# Description

    void SplFixedArray::offsetUnset(int $index)

Unsets the value at the specified index.

# Parameters

`index`  
The index being unset.

# Return Values

# Errors/Exceptions

Throws `RuntimeException` when `index` is outside the defined size of the array or when `index` cannot be parsed as an integer.
