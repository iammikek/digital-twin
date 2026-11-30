<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/timestampinterface/getincrement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\TimestampInterface::getIncrement

Returns the increment component of this TimestampInterface

# Description

    int MongoDB\BSON\TimestampInterface::getIncrement()

# Parameters

# Return Values

Returns the increment component of this TimestampInterface.

> [!WARNING]
> On 32-bit systems this method may return a negative number. Although the increment and timestamp parts of the BSON timestamp type consists of two unsigned 32-bit values, PHP can not represent these on 32-bit platforms.

# See Also

MongoDB\BSON\Timestamp::getIncrement
