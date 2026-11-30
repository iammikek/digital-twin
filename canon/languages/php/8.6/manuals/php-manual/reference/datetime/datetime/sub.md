<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/sub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::sub

date_sub

Subtracts an amount of days, months, years, hours, minutes and seconds from a DateTime object

# Description

    DateTime DateTime::sub(DateInterval $interval)

    DateTime date_sub(DateTime $object, DateInterval $interval)

Modifies the specified DateTime object, by subtracting the specified `DateInterval` object.

Like DateTimeImmutable::sub but works with `DateTime`.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`interval`  
A `DateInterval` object

# Return Values

# Errors/Exceptions

Object Oriented API only: If an unsupported operation is attempted, such as using a `DateInterval` object representing relative time specifications such as `next weekday`, a DateInvalidOperationException is thrown.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Now throws a DateInvalidOperationException with DateTime::sub, instead of a warning when an unsupported operation is attempted. `date_sub` has not been changed. |

# See Also

DateTimeImmutable::sub
