<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/gmstrftime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmstrftime

Format a GMT/UTC time/date according to locale settings

<div data-wrapper="1" role="alternatives">

gmdate

</div>

<div data-wrapper="1" role="alternatives">

IntlDateFormatter::format

</div>

# Description

    string gmstrftime(string $format, [int $timestamp = null])

Behaves the same as `strftime` except that the time returned is Greenwich Mean Time (GMT). For example, when run in Eastern Standard Time (GMT -0500), the first line below prints "Dec 31 1998 20:00:00", while the second prints "Jan 01 1999 01:00:00".

> [!WARNING]
> This function depends on operating system locale information, which might be inconsistent with each other, or not available at all. Instead use the IntlDateFormatter::format method.

# Parameters

`format`  
See description in `strftime`.

# Return Values

Returns a string formatted according to the given format string using the given `timestamp` or the current local time if no timestamp is given. Month and weekday names and other language dependent strings respect the current locale set with `setlocale`. On failure, `false` is returned.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 8.0.0   | `timestamp` is nullable now. |

# Examples

<div class="example">

<div class="title">

`gmstrftime` example

</div>

```
<?php

setlocale(LC_TIME, 'es_ES.UTF-8');
date_default_timezone_set('EST');

echo strftime("%B %d %Y %H:%M:%S",   mktime(20, 0, 0, 12, 31, 98)) . "\n";
echo gmstrftime("%B %d %Y %H:%M:%S", mktime(20, 0, 0, 12, 31, 98));

   
```

    Deprecated: Function strftime() is deprecated since 8.1, use IntlDateFormatter::format() instead in script on line 6
    diciembre 31 1998 20:00:00

    Deprecated: Function gmstrftime() is deprecated since 8.1, use IntlDateFormatter::format() instead in script on line 7
    enero 01 1999 01:00:00

       

</div>

# See Also

IntlDateFormatter::format, DateTimeInterface::format, `strftime`
