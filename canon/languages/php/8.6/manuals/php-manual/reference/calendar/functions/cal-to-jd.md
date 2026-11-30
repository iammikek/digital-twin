<!-- Source: PHP Documentation, php/doc-en, reference/calendar/functions/cal-to-jd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cal_to_jd

Converts from a supported calendar to Julian Day Count

# Description

    int cal_to_jd(int $calendar, int $month, int $day, int $year)

`cal_to_jd` calculates the Julian day count for a date in the specified `calendar`. Supported `calendar`s are `CAL_GREGORIAN`, `CAL_JULIAN`, `CAL_JEWISH` and `CAL_FRENCH`.

# Parameters

`calendar`  
Calendar to convert from, one of `CAL_GREGORIAN`, `CAL_JULIAN`, `CAL_JEWISH` or `CAL_FRENCH`.

`month`  
The month as a number, the valid range depends on the `calendar`

`day`  
The day as a number, the valid range depends on the `calendar`

`year`  
The year as a number, the valid range depends on the `calendar`

# Return Values

A Julian Day number.

# Errors/Exceptions

Throws a ValueError if `calendar` is not a valid calendar ID, if `month` is less than `1`, or if `month`, `day` or `year` exceeds the supported 32-bit range. Other invalid dates return `0`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `calendar` is not a valid calendar ID. Previously, an `E_WARNING` was raised and `false` was returned. |

# See Also

`cal_from_jd`, `frenchtojd`, `gregoriantojd`, `jewishtojd`, `juliantojd`, `unixtojd`
