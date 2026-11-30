<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/fromjson.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::fromJSON

Construct a new document instance from a JSON string

# Description

    MongoDB\BSON\Document MongoDB\BSON\Document::fromJSON(string $json)

Converts an [extended JSON](https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/) string to its BSON representation.

# Parameters

`json` (`string`)  
JSON value to be converted.

# Return Values

Returns a new `MongoDB\BSON\Document` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\UnexpectedValueException

if the JSON value cannot be converted to a BSON document (e.g. due to a syntax error).

# See Also

MongoDB\BSON\Document::fromPHP

MongoDB\BSON\Document::fromBSON

MongoDB Extended JSON

BSON Types
