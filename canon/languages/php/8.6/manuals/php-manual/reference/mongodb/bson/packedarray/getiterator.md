<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/getiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::getIterator

Returns an iterator for the BSON array

# Description

    MongoDB\BSON\Iterator MongoDB\BSON\PackedArray::getIterator()

# Parameters

# Return Values

Returns a `MongoDB\BSON\Iterator` instance that can be used to iterate over all indexes in the array.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\UnexpectedValueException

if the BSON iterator could not be initialized.

# See Also

BSON Types
