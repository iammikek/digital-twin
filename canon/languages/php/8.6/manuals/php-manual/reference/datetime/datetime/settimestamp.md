<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/settimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::setTimestamp

date_timestamp_set

Sets the date and time based on an Unix timestamp

# Description

    DateTime DateTime::setTimestamp(int $timestamp)

    DateTime date_timestamp_set(DateTime $object, int $timestamp)

Sets the date and time based on an Unix timestamp.

Like DateTimeImmutable::setTimestamp but works with `DateTime`.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`timestamp`  
Unix timestamp representing the date. Setting timestamps outside the range of `int` is possible by using DateTimeImmutable::modify with the `@` format.

# Return Values

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# See Also

DateTimeImmutable::setTimestamp

DateTime::setMicrosecond
