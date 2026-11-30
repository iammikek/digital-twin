<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::offsetUnset

Implementation of

ArrayAccess

# Description

    void MongoDB\BSON\Document::offsetUnset(mixed $key)

Unsets the value at the specified index.

# Parameters

`key`  
The index being unset.

# Return Values

# Errors/Exceptions

Always throws a

MongoDB\Driver\Exception\LogicException

.
