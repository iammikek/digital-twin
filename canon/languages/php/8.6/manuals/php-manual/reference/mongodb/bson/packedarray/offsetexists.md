<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::offsetExists

Returns whether a index is present in the array

# Description

    bool MongoDB\BSON\PackedArray::offsetExists(mixed $key)

# Parameters

`key`  
The index to look for in the array.

# Return Values

Returns `true` if the index is present in the array and `false` otherwise.

# See Also

ArrayAccess::offsetExists, MongoDB\BSON\PackedArray::has
