<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/setrepeatedwalltimeoption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::setRepeatedWallTimeOption

Set behavior for handling repeating wall times at negative timezone offset transitions

# Description

    true IntlCalendar::setRepeatedWallTimeOption(int $option)

    true intlcal_set_repeated_wall_time_option(IntlCalendar $calendar, int $option)

Sets the current strategy for dealing with wall times that are repeated whenever the clock is set back during dailight saving time end transitions. The default value is `IntlCalendar::WALLTIME_LAST` (take the post-DST instant). The other possible value is `IntlCalendar::WALLTIME_FIRST` (take the instant that occurs during DST).

This function requires ICU 4.9 or later.

# Parameters

`calendar`  

`option`  
One of the constants `IntlCalendar::WALLTIME_FIRST` or `IntlCalendar::WALLTIME_LAST`.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

See the example on `IntlCalendar::getRepeatedWallTimeOption`.

# See Also

intlCalendar::getRepeatedWallTimeOption, intlCalendar::setSkippedWallTimeOption, intlCalendar::getSkippedWallTimeOption
