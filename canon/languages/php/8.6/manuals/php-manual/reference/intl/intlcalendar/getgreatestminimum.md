<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getgreatestminimum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getGreatestMinimum

Get the largest local minimum value for a field

# Description

    int IntlCalendar::getGreatestMinimum(int $field)

    int intlcal_get_greatest_minimum(IntlCalendar $calendar, int $field)

Returns the largest local minimum for a field. This should be a value larger or equal to that returned by `IntlCalendar::getActualMinimum`, which is in its turn larger or equal to that returned by `IntlCalendar::getMinimum`. All these three functions return the same value for the Gregorian calendar.

# Parameters

`calendar`  

`field`  

# Return Values

An `int` representing a field value, in the fieldʼs unit,.
