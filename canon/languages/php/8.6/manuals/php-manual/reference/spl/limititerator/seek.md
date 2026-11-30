<!-- Source: PHP Documentation, php/doc-en, reference/spl/limititerator/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LimitIterator::seek

Seek to the given position

# Description

    int LimitIterator::seek(int $offset)

Moves the iterator to the offset specified by `offset`.

# Parameters

`offset`  
The position to seek to.

# Return Values

Returns the offset position after seeking.

# Errors/Exceptions

Throws an `OutOfBoundsException` if the position is outside of the limits specified in LimitIterator::\_\_construct.

# See Also

LimitIterator::current, LimitIterator::key, LimitIterator::rewind, LimitIterator::next, LimitIterator::valid
