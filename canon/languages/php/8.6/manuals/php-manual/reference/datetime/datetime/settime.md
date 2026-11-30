<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/settime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::setTime

date_time_set

Sets the time

# Description

    DateTime DateTime::setTime(int $hour, int $minute, [int $second = 0], [int $microsecond = 0])

    DateTime date_time_set(DateTime $object, int $hour, int $minute, [int $second = 0], [int $microsecond = 0])

Resets the current time of the DateTime object to a different time.

Like DateTimeImmutable::setTime but works with `DateTime`.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`hour`  
Hour of the time.

`minute`  
Minute of the time.

`second`  
Second of the time.

`microsecond`  
Microsecond of the time.

# Return Values

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |
| 8.1.0 | The behaviour with double existing hours (during the fall-back DST transition) changed. Previously PHP would pick the second occurrence (after the DST transition), instead of the first occurrence (before DST transition). |
| 7.1.0 | The `microsecond` parameter was added. |

# See Also

DateTimeImmutable::setTime
