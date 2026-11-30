<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/setdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::setDate

date_date_set

Sets the date

# Description

    DateTime DateTime::setDate(int $year, int $month, int $day)

    DateTime date_date_set(DateTime $object, int $year, int $month, int $day)

Resets the current date of the DateTime object to a different date.

Like DateTimeImmutable::setDate but works with `DateTime`, and changes the existing object.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`year`  
Year of the date.

`month`  
Month of the date.

`day`  
Day of the date.

# Return Values

# See Also

DateTimeImmutable::setDate
