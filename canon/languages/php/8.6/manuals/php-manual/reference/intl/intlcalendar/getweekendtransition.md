<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getweekendtransition.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getWeekendTransition

Get time of the day at which weekend begins or ends

# Description

    int IntlCalendar::getWeekendTransition(int $dayOfWeek)

    int intlcal_get_weekend_transition(IntlCalendar $calendar, int $dayOfWeek)

Returns the number of milliseconds after midnight at which the weekend begins or ends.

This is only applicable for days of the week for which `IntlCalendar::getDayOfWeekType` returns either `IntlCalendar::DOW_TYPE_WEEKEND_OFFSET` or `IntlCalendar::DOW_TYPE_WEEKEND_CEASE`. Calling this function for other days of the week is an error condition.

This function requires ICU 4.4 or later.

# Parameters

`calendar`  

`dayOfWeek`  
One of the constants `IntlCalendar::DOW_SUNDAY`, `IntlCalendar::DOW_MONDAY`, …, `IntlCalendar::DOW_SATURDAY`.

# Return Values

The number of milliseconds into the day at which the weekend begins or ends.

# Examples

See example on `IntlCalendar::getDayOfWeekType`.
