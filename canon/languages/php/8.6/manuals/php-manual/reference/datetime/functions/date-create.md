<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/date-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

date_create

create a new

DateTime

object

# Description

    DateTime date_create([string $datetime = "now"], [DateTimeZone $timezone = null])

This is the procedural version of DateTime::\_\_construct.

Unlike the `DateTime` constructor, it will return `false` instead of an exception if the passed in `datetime` string is invalid.

# Parameters

See [DateTimeImmutable::\_\_construct](#datetimeimmutable.construct).

# Return Values

Returns a new DateTime instance

# See Also

DateTimeImmutable::\_\_construct

DateTimeImmutable::createFromFormat

DateTime::\_\_construct
