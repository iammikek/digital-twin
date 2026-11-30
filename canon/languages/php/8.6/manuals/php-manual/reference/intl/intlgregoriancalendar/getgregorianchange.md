<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlgregoriancalendar/getgregorianchange.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlGregorianCalendar::getGregorianChange

Get the Gregorian Calendar change date

# Description

    float IntlGregorianCalendar::getGregorianChange()

    float intlgregcal_get_gregorian_change(IntlGregorianCalendar $calendar)

Gets the Gregorian Calendar change date. This is the point at which the calendar switches from Julian dates to Gregorian dates, expressed as a Unix timestamp in milliseconds. It defaults to midnight (UTC) on October 15, 1582.

# Parameters

`calendar`  
An `IntlGregorianCalendar` instance.

# Return Values

Returns the change date.
