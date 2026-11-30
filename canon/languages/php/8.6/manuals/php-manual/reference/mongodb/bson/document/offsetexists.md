<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/document/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Document::offsetExists

Returns whether a key is present in the document

# Description

    bool MongoDB\BSON\Document::offsetExists(mixed $key)

# Parameters

`key`  
The key to look for in the document.

# Return Values

Returns `true` if the key is present in the document and `false` otherwise.

# See Also

ArrayAccess::offsetExists, MongoDB\BSON\Document::has
