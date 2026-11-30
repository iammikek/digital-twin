<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/binary/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Binary::toArray

Returns the vector as an array for a Binary with subtype

MongoDB\BSON\Binary::SUBTYPE_VECTOR

# Description

    array MongoDB\BSON\Binary::toArray()

# Parameters

# Return Values

Returns an array containing the vector data.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\LogicException

if the subtype is not

MongoDB\BSON\Binary::SUBTYPE_VECTOR

.

# See Also

MongoDB\BSON\Binary::fromVector

BSON Types
