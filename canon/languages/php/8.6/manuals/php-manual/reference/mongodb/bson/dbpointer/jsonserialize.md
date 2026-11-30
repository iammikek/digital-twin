<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/dbpointer/jsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\DBPointer::jsonSerialize

Returns a representation that can be converted to JSON

# Description

    mixed MongoDB\BSON\DBPointer::jsonSerialize()

# Parameters

# Return Values

Returns data which can be serialized by `json_encode` to produce an extended JSON representation of the `MongoDB\BSON\DBPointer`.

# Errors/Exceptions

# See Also

JsonSerializable::jsonSerialize

json_encode

MongoDB\BSON\toCanonicalExtendedJSON

MongoDB\BSON\toRelaxedExtendedJSON

MongoDB Extended JSON
