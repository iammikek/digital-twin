<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/binary/getvectortype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Binary::getVectorType

Returns the data type for a Binary with the vector subtype

# Description

    MongoDB\BSON\VectorType MongoDB\BSON\Binary::getVectorType()

# Parameters

# Return Values

Returns the data type of the Binary vector.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\LogicException

if the subtype is not

MongoDB\BSON\Binary::SUBTYPE_VECTOR

.

# See Also

BSON Types

MongoDB\BSON\VectorType
