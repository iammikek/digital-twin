<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/setlenient.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::setLenient

Set whether date/time interpretation is to be lenient

# Description

    true IntlCalendar::setLenient(bool $lenient)

    true intlcal_set_lenient(IntlCalendar $calendar, bool $lenient)

Defines whether the calendar is ‘lenient mode’. In such a mode, some of out-of-bounds values for some fields are accepted, the behavior being similar to that of `IntlCalendar::add` (i.e., the value wraps around, carrying into more significant fields each time). If the lenient mode is off, then such values will generate an error.

# Parameters

`calendar`  

`lenient`  
Use `true` to activate the lenient mode; `false` otherwise.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

See the example in `IntlCalendar::isLenient`.
