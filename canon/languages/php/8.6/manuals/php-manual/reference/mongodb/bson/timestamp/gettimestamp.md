<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/timestamp/gettimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Timestamp::getTimestamp

Returns the timestamp component of this Timestamp

# Description

    int MongoDB\BSON\Timestamp::getTimestamp()

The timestamp component of a Timestamp is its most significant 32 bits, which denotes the number of seconds since the Unix epoch. This value is read as an unsigned 32-bit integer with big-endian byte order.

# Parameters

# Return Values

Returns the timestamp component of this Timestamp.

> [!WARNING]
> On 32-bit systems this method may return a negative number. Although the increment and timestamp parts of the BSON timestamp type consists of two unsigned 32-bit values, PHP can not represent these on 32-bit platforms.

# Errors/Exceptions

# See Also

BSON Types: Timestamps
