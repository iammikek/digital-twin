<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::offsetSet

Implementation of

ArrayAccess

# Description

    void MongoDB\BSON\PackedArray::offsetSet(mixed $key, mixed $value)

Sets the value at the specified `key` to `value`.

# Parameters

`key`  
The index being set.

`value`  
The new value for the `key`.

# Return Values

# Errors/Exceptions

Always throws a

MongoDB\Driver\Exception\LogicException

.
