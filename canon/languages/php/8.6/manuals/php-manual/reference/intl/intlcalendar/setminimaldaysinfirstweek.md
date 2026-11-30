<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/setminimaldaysinfirstweek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::setMinimalDaysInFirstWeek

Set minimal number of days the first week in a year or month can have

# Description

    true IntlCalendar::setMinimalDaysInFirstWeek(int $days)

    true intlcal_set_minimal_days_in_first_week(IntlCalendar $calendar, int $days)

Sets the smallest number of days the first week of a year or month must have in the new year or month. For instance, in the Gregorian calendar, if this value is 1, then the first week of the year will necessarily include January 1st, while if this value is 7, then the week with January 1st will be the first week of the year only if the day of the week for January 1st matches the day of the week returned by `IntlCalendar::getFirstDayOfWeek`; otherwise it will be the previous yearʼs last week.

# Parameters

`calendar`  

`days`  
The number of minimal days to set.

# Return Values

# Errors/Exceptions

`ValueError` if `days` is out of range (less than `1` or more than `7`).

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A `ValueError` is now thrown on invalid input. Previously, `false` was returned. |
