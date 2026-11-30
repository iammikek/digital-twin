<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/isset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::isSet

Whether a field is set

# Description

    bool IntlCalendar::isSet(int $field)

    bool intlcal_is_set(IntlCalendar $calendar, int $field)

Returns whether a field is set (as opposed to [clear](#intlcalendar.clear)). Set fields take priority over unset fields and their default values when the date/time is being calculated. Fields set later take priority over fields set earlier.

# Parameters

`calendar`  

`field`  

# Return Values

Assuming there are no argument errors, returns `true` if the field is set.

# Examples

See the example on `IntlCalendar::clear`.

# See Also

IntlCalendar::clear, IntlCalendar::set
