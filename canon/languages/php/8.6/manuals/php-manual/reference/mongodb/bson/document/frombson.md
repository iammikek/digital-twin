<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/frombson.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::fromBSON

Construct a new document instance from a BSON string

# Description

    MongoDB\BSON\Document MongoDB\BSON\Document::fromBSON(string $bson)

# Parameters

`bson` (`string`)  
A string containing a document in BSON format.

# Return Values

Returns a new `MongoDB\BSON\Document` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\UnexpectedValueException

if

bson

is an invalid BSON string or contains more than a single document.

# See Also

MongoDB\BSON\Document::fromPHP

MongoDB\BSON\Document::fromJSON

BSON Types
