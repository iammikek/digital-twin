<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/fromphp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::fromPHP

Construct a new BSON array instance from PHP data

# Description

    MongoDB\BSON\PackedArray MongoDB\BSON\PackedArray::fromPHP(array $value)

# Parameters

`value` (`array`)  
The PHP array to convert to a BSON array. The array must be a list (i.e. have sequential numeric keys starting with `0`).

# Return Values

Returns a new `MongoDB\BSON\PackedArray` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if the given array is not a list (i.e. has sequential numeric keys starting with

0

).

# See Also

BSON Types
