<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::add

date_add

Modifies a DateTime object, with added amount of days, months, years, hours, minutes and seconds

# Description

    DateTime DateTime::add(DateInterval $interval)

    DateTime date_add(DateTime $object, DateInterval $interval)

Adds the specified `DateInterval` object to the specified `DateTime` object.

Like DateTimeImmutable::add but works with `DateTime`.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`interval`  
A `DateInterval` object

# Return Values

# See Also

DateTimeImmutable::add
