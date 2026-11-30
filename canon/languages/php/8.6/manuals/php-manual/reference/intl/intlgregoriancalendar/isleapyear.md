<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlgregoriancalendar/isleapyear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlGregorianCalendar::isLeapYear

Determine if the given year is a leap year

# Description

    bool IntlGregorianCalendar::isLeapYear(int $year)

    bool intlgregcal_is_leap_year(IntlGregorianCalendar $calendar, int $year)

Determines whether the given `year` is a leap year in the Gregorian calendar.

# Parameters

`calendar`  
An `IntlGregorianCalendar` instance.

`year`  
The year to check.

# Return Values

Returns `true` for leap years, `false` otherwise and on failure.
