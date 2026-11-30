<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/setisodate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::setISODate

date_isodate_set

Sets the ISO date

# Description

    DateTime DateTime::setISODate(int $year, int $week, [int $dayOfWeek = 1])

    DateTime date_isodate_set(DateTime $object, int $year, int $week, [int $dayOfWeek = 1])

Set a date according to the ISO 8601 standard - using weeks and day offsets rather than specific dates.

Like DateTimeImmutable::setISODate but works with `DateTime`.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`year`  
Year of the date.

`week`  
Week of the date.

`dayOfWeek`  
Offset from the first day of the week.

# Return Values

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# See Also

DateTimeImmutable::setISODate
