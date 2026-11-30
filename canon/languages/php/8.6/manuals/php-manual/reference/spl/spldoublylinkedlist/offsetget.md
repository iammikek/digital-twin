<!-- Source: PHP Documentation, php/doc-en, reference/spl/spldoublylinkedlist/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplDoublyLinkedList::offsetGet

Returns the value at the specified \$index

# Description

    mixed SplDoublyLinkedList::offsetGet(int $index)

# Parameters

`index`  
The index with the value.

# Return Values

The value at the specified `index`.

# Errors/Exceptions

Throws `OutOfRangeException` when `index` is out of bounds or when `index` cannot be parsed as an integer.
