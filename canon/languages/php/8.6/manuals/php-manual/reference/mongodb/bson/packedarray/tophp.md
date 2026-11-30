<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/tophp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::toPHP

Returns the PHP representation of the BSON array

# Description

    array MongoDB\BSON\PackedArray::toPHP([array $typeMap = null])

# Parameters

# Return Values

The decoded PHP value.

> [!NOTE]
> When encountering a value encoded as 64-bit integer in the BSON array, the return value of this method will be a `MongoDB\BSON\Int64` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if a class in the type map cannot be instantiated or does not implement

MongoDB\BSON\Unserializable

.

# See Also

MongoDB\BSON\toPHP

BSON Types
