<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/getiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::getIterator

Returns an iterator for the BSON document

# Description

    MongoDB\BSON\Iterator MongoDB\BSON\Document::getIterator()

# Parameters

# Return Values

Returns a `MongoDB\BSON\Iterator` instance that can be used to iterate over all keys in the document.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\UnexpectedValueException

if the BSON iterator could not be initialized.

# See Also

BSON Types
