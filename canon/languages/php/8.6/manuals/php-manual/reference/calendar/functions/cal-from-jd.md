<!-- Source: PHP Documentation, php/doc-en, reference/calendar/functions/cal-from-jd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cal_from_jd

Converts from Julian Day Count to a supported calendar

# Description

    array cal_from_jd(int $julian_day, int $calendar)

`cal_from_jd` converts the Julian day given in `julian_day` into a date of the specified `calendar`. Supported `calendar` values are `CAL_GREGORIAN`, `CAL_JULIAN`, `CAL_JEWISH` and `CAL_FRENCH`.

# Parameters

`julian_day`  
Julian day as integer

`calendar`  
Calendar to convert to

# Return Values

Returns an array containing calendar information like month, day, year, day of week (`dow`), abbreviated and full names of weekday and month and the date in string form "month/day/year". The day of week ranges from `0` (Sunday) to `6` (Saturday).

# Errors/Exceptions

Throws a ValueError if `calendar` is not a valid calendar ID.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `calendar` is not a valid calendar ID. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`cal_from_jd` example

</div>

```
<?php
$today = unixtojd(mktime(0, 0, 0, 8, 16, 2003));
print_r(cal_from_jd($today, CAL_GREGORIAN));
?>

    
```

    Array
    (
        [date] => 8/16/2003
        [month] => 8
        [day] => 16
        [year] => 2003
        [dow] => 6
        [abbrevdayname] => Sat
        [dayname] => Saturday
        [abbrevmonth] => Aug
        [monthname] => August
    )

        

</div>

# See Also

`cal_to_jd`, `jdtofrench`, `jdtogregorian`, `jdtojewish`, `jdtojulian`, `jdtounix`
