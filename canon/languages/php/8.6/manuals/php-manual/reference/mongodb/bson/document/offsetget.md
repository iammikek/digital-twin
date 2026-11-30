<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::offsetGet

Returns the value of a key in the document

# Description

    mixed MongoDB\BSON\Document::offsetGet(mixed $key)

# Parameters

`key`  
The key to retrieve from the document.

# Return Values

Returns the value associated with the given key. If the key is not present in the document, an exception is thrown.

> [!NOTE]
> When encountering a value encoded as 64-bit integer in the BSON document, the return value of this method will be a `MongoDB\BSON\Int64` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

if the key is not present in the document.

# See Also

ArrayAccess::offsetGet, MongoDB\BSON\Document::get
