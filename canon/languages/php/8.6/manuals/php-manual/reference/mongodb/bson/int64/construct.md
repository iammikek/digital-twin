<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/int64/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Int64::\_\_construct

Construct a new Int64

# Description

    MongoDB\BSON\Int64::__construct(int $value)

Creates a new `MongoDB\BSON\Int64` instance for the given integer value.

# Parameters

`value` (`intstring`)  
The value to assign to the `Int64` instance. This value can be provided as an `int` or `string`, the latter being required on 32-bit platforms to represent 64-bit values.

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.16.0 | This method was made public to support creating Int64 instances when working with raw BSON. |

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if string

value

cannot be parsed as a 64-bit integer.

# See Also

BSON Types
