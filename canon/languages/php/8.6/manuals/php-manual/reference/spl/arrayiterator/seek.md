<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::seek

Seeks to a position

# Description

    void ArrayIterator::seek(int $offset)

Seeks to a given position in the iterator.

# Parameters

`offset`  
The position to seek to.

# Return Values

# Errors/Exceptions

Throws an `OutOfBoundsException` if the `offset` is not seekable.
