<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getminimum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getMinimum

Get the global minimum value for a field

# Description

    int IntlCalendar::getMinimum(int $field)

    int intlcal_get_minimum(IntlCalendar $calendar, int $field)

Gets the global minimum for a field, in this specific calendar. This value is smaller or equal to that returned by `IntlCalendar::getActualMinimum`, which is in its turn smaller or equal to that returned by `IntlCalendar::getGreatestMinimum`. For the Gregorian calendar, these three functions always return the same value (for each field).

# Parameters

`calendar`  

`field`  

# Return Values

An `int` representing a value for the given field in the fieldʼs unit.
