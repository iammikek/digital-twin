<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getactualminimum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getActualMinimum

The minimum value for a field, considering the objectʼs current time

# Description

    int IntlCalendar::getActualMinimum(int $field)

    int intlcal_get_actual_minimum(IntlCalendar $calendar, int $field)

Returns a fieldʼs relative minimum value around the current time. The exact semantics vary by field, but in the general case this is the value that would be obtained if one would set the field value into the [greatest relative minimum](#intlcalendar.getgreatestminimum) for the field and would decrement it until reaching the [global minimum](#intlcalendar.getminimum) or the field value wraps around, in which the value returned would be the global minimum or the value before the wrapping, respectively.

For the Gregorian calendar, this is always the same as `IntlCalendar::getMinimum`.

# Parameters

`calendar`  

`field`  

# Return Values

An `int` representing the minimum value in the fieldʼs unit.

# See Also

IntlCalendar::getMinimum, IntlCalendar::getGreatestMinimum, IntlCalendar::getActualMaximum
