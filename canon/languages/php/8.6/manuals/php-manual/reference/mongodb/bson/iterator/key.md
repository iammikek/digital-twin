<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/iterator/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Iterator::key

Returns the key of the current element

# Description

    string MongoDB\BSON\Iterator::key()

# Parameters

# Return Values

Returns the key of the current element. When iterating a BSON document, the key will always be a `string`. When iterating a BSON array, the key will be an `int`.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\LogicException

if the iterator is not valid.

# See Also

Iterator::key
