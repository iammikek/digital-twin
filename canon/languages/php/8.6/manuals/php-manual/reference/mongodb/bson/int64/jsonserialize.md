<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/int64/jsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Int64::jsonSerialize

Returns a representation that can be converted to JSON

# Description

    mixed MongoDB\BSON\Int64::jsonSerialize()

# Parameters

# Return Values

Returns data which can be serialized by `json_encode` to produce an extended JSON representation of the `MongoDB\BSON\Int64`.

> [!NOTE]
> The output is consistent with the `MongoDB\BSON\toCanonicalExtendedJSON` function, which uses the [canonical](https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md#canonical-extended-json-example) extended JSON format. This differs from other BSON classes, which use the driver-specific legacy extended JSON format (`MongoDB\BSON\toJSON`), in order to ensure that the 64-bit integer value is correctly represented on 32-bit platforms.

# Errors/Exceptions

# See Also

JsonSerializable::jsonSerialize

json_encode

MongoDB\BSON\toCanonicalExtendedJSON

MongoDB\BSON\toRelaxedExtendedJSON

MongoDB Extended JSON
