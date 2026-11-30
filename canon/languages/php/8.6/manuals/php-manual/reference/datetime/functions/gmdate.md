<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/gmdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmdate

Format a GMT/UTC date/time

# Description

    string gmdate(string $format, [int $timestamp = null])

Identical to the `date` function except that the time returned is Greenwich Mean Time (GMT).

# Parameters

`format`  
The format of the outputted date `string`. See the formatting options for the `date` function.

# Return Values

Returns a formatted date string.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 8.0.0   | `timestamp` is nullable now. |

# Examples

<div class="example">

<div class="title">

`gmdate` example

</div>

```
<?php
date_default_timezone_set("Europe/Helsinki");

echo date("M d Y H:i:s e", mktime(0, 0, 0, 1, 1, 1998)) . "\n";
echo gmdate("M d Y H:i:s e", mktime(0, 0, 0, 1, 1, 1998));

    
```

    Jan 01 1998 00:00:00 Europe/Helsinki
    Dec 31 1997 22:00:00 UTC

        

</div>

# See Also

DateTimeImmutable::\_\_construct, DateTimeInterface::format, `date`, `mktime`, `gmmktime`, IntlDateFormatter::format
