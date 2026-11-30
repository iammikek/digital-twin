<!-- Source: PHP Documentation, php/doc-en, reference/spl/spldoublylinkedlist/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplDoublyLinkedList::offsetSet

Sets the value at the specified \$index to \$value

# Description

    void SplDoublyLinkedList::offsetSet(int $index, mixed $value)

Sets the value at the specified `index` to `value`.

# Parameters

`index`  
The index being set. If `null`, the next value will be added after the last item.

`value`  
The new value for the `index`.

# Return Values

# Errors/Exceptions

Throws `OutOfRangeException` when `index` is out of bounds or when `index` cannot be parsed as an integer.
