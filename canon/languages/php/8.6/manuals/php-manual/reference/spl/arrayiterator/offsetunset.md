<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::offsetUnset

Unset value for an offset

# Description

    void ArrayIterator::offsetUnset(mixed $key)

Unsets a value for an offset.

If iteration is in progress, and ArrayIterator::offsetUnset is used to unset the current index of iteration, the iteration position will be advanced to the next index. Since the iteration position is also advanced at the end of a [`foreach`](#control-structures.foreach) loop body, use of ArrayIterator::offsetUnset inside a [`foreach`](#control-structures.foreach) loop may result in indices being skipped.

# Parameters

`key`  
The offset to unset.

# Return Values

# See Also

ArrayIterator::offsetGet, ArrayIterator::offsetSet
