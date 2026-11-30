<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/before.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::before

Whether this objectʼs time is before that of the passed object

# Description

    bool IntlCalendar::before(IntlCalendar $other)

    bool intlcal_before(IntlCalendar $calendar, IntlCalendar $other)

Returns whether this objectʼs time precedes the argumentʼs time.

# Parameters

`calendar`  

`other`  
The calendar whose time will be checked against the primary objectʼs time.

# Return Values

Returns `true` if this objectʼs current time is before that of the `calendar` argumentʼs time. Returns `false` otherwise.
