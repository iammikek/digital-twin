<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/date-create-immutable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

date_create_immutable

create a new

DateTimeImmutable

object

# Description

    DateTimeImmutable date_create_immutable([string $datetime = "now"], [DateTimeZone $timezone = null])

This is the procedural version of DateTimeImmutable::\_\_construct.

Unlike the `DateTimeImmutable` constructor, it will return `false` instead of an exception if the passed in `datetime` string is invalid.

# Parameters

See [DateTimeImmutable::\_\_construct](#datetimeimmutable.construct).

# Return Values

Returns a new DateTimeImmutable instance

# See Also

DateTimeImmutable::createFromFormat
