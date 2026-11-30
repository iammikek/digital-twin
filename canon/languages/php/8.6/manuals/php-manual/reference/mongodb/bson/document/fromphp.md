<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/fromphp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::fromPHP

Construct a new document instance from PHP data

# Description

    MongoDB\BSON\Document MongoDB\BSON\Document::fromPHP(object $value)

# Parameters

`value` (`objectarray`)  
A PHP object or array containing the document. When passing an array with numeric keys, the numeric values are converted to strings and used as document keys.

# Return Values

Returns a new `MongoDB\BSON\Document` instance.

# Errors/Exceptions

# See Also

MongoDB\BSON\Document::fromBSON

MongoDB\BSON\Document::fromJSON

BSON Types
