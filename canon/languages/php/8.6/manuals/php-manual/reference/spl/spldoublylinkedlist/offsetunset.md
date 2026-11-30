<!-- Source: PHP Documentation, php/doc-en, reference/spl/spldoublylinkedlist/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplDoublyLinkedList::offsetUnset

Unsets the value at the specified \$index

# Description

    void SplDoublyLinkedList::offsetUnset(int $index)

Unsets the value at the specified index.

# Parameters

`index`  
The index being unset.

# Return Values

# Errors/Exceptions

Throws `OutOfRangeException` when `index` is out of bounds or when `index` cannot be parsed as an integer.
