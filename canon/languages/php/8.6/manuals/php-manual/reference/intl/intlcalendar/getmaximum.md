<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getmaximum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getMaximum

Get the global maximum value for a field

# Description

    int IntlCalendar::getMaximum(int $field)

    int intlcal_get_maximum(IntlCalendar $calendar, int $field)

Gets the global maximum for a field, in this specific calendar. This value is larger or equal to that returned by `IntlCalendar::getActualMaximum`, which is in its turn larger or equal to that returned by `IntlCalendar::getLeastMaximum`.

# Parameters

`calendar`  

`field`  

# Return Values

An `int` representing a field value in the fieldʼs unit.

# See Also

IntlCalendar::getActualMaximum, IntlCalendar::getLeastMaximum, IntlCalendar::getMinimum
