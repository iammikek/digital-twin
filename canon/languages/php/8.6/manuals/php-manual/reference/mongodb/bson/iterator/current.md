<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/iterator/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Iterator::current

Returns the current element

# Description

    mixed MongoDB\BSON\Iterator::current()

# Parameters

# Return Values

Returns the value of the current element.

> [!NOTE]
> When encountering a value encoded as 64-bit integer in the BSON structure, the return value of this method will be a `MongoDB\BSON\Int64` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\LogicException

if the iterator is not valid.

# See Also

Iterator::current
