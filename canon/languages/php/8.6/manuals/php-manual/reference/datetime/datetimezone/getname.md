<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimezone/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeZone::getName

timezone_name_get

Returns the name of the timezone

# Description

    string DateTimeZone::getName()

    string timezone_name_get(DateTimeZone $object)

Returns the name of the timezone.

# Parameters

`object`  
The `DateTimeZone` for which to get a name.

# Return Values

Depending on zone type, UTC offset (type 1), timezone abbreviation (type 2), and timezone identifiers as published in the IANA timezone database (type 3), the descriptor string to create a new `DateTimeZone` object with the same offset and/or rules. For example `02:00`, `CEST`, or one of the timezone names in the [list of timezones](#timezones).
