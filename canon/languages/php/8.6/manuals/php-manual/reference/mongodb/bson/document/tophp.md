<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/tophp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::toPHP

Returns the PHP representation of the BSON document

# Description

    array MongoDB\BSON\Document::toPHP([array $typeMap = null])

Unserializes the BSON document to its PHP representation. The `typeMap` parameter may be used to control the PHP types used for converting BSON arrays and documents (both root and embedded).

# Parameters

# Return Values

The decoded PHP value.

> [!NOTE]
> When encountering a value encoded as 64-bit integer in the BSON document, the return value of this method will be a `MongoDB\BSON\Int64` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if a class in the type map cannot be instantiated or does not implement

MongoDB\BSON\Unserializable

.

# See Also

MongoDB\BSON\toPHP

BSON Types
