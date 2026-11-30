<!-- Source: PHP Documentation, php/doc-en, reference/calendar/functions/jdtojewish.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

jdtojewish

Converts a Julian day count to a Jewish calendar date

# Description

    string jdtojewish(int $julian_day, [bool $hebrew = false], [int $flags = 0])

Converts a Julian Day Count to the Jewish Calendar.

# Parameters

`julian_day`  
A julian day number as integer

`hebrew`  
If the `hebrew` parameter is set to `true`, the `flags` parameter is used for Hebrew, ISO-8859-8 encoded string based, output format.

`flags`  
A bitmask which may consist of `CAL_JEWISH_ADD_ALAFIM_GERESH`, `CAL_JEWISH_ADD_ALAFIM` and `CAL_JEWISH_ADD_GERESHAYIM`.

# Return Values

The Jewish date as a string in the form "month/day/year", or an ISO-8859-8 encoded Hebrew date string, according to the `hebrew` parameter.

# Errors/Exceptions

Throws a ValueError if `hebrew` is `true` and the year is not between `1` and `9999`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if the year is out of range when `hebrew` is `true`. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`jdtojewish` Example

</div>

```
<?php
$jd = gregoriantojd(10, 8, 2002);
echo jdtojewish($jd, true), PHP_EOL,
     jdtojewish($jd, true, CAL_JEWISH_ADD_GERESHAYIM), PHP_EOL,
     jdtojewish($jd, true, CAL_JEWISH_ADD_ALAFIM), PHP_EOL,
     jdtojewish($jd, true,CAL_JEWISH_ADD_ALAFIM_GERESH), PHP_EOL;
?>

    
```

    ב חשון התשסג
    ב' חשון התשס"ג
    ב חשון ה אלפים תשסג
    ב חשון ה'תשסג

        

</div>

# See Also

`jewishtojd`, `cal_from_jd`
