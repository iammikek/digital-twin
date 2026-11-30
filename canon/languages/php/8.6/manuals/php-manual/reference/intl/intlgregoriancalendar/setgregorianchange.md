<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlgregoriancalendar/setgregorianchange.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlGregorianCalendar::setGregorianChange

Set the Gregorian Calendar change date

# Description

    bool IntlGregorianCalendar::setGregorianChange(float $timestamp)

    bool intlgregcal_set_gregorian_change(IntlGregorianCalendar $calendar, float $timestamp)

Sets the Gregorian Calendar change date. This is the point at which the calendar switches from Julian dates to Gregorian dates, expressed as a Unix timestamp in milliseconds.

# Parameters

`calendar`  
An `IntlGregorianCalendar` instance.

`timestamp`  
The Gregorian Calendar change date, expressed as a Unix timestamp in milliseconds.

# Return Values
