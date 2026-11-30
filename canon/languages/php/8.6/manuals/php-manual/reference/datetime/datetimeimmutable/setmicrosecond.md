<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/setmicrosecond.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::setMicrosecond

Sets microsecond part of the time

# Description

    static DateTimeImmutable::setMicrosecond(int $microsecond)

Returns a new `DateTimeImmutable` object constructed from the old one, with modified microsecond part.

# Parameters

`microsecond`  
The microsecond value to set (`0` to `999999`).

# Return Values

# Errors/Exceptions

If the `microsecond` is outside the range \[`0`, `999999`\], a DateRangeError is thrown.

# Examples

<div id="datetimeimmutable.setmicrosecond.example.basic" class="example">

<div class="title">

DateTimeImmutable::setMicrosecond example

</div>

```
<?php
$date = DateTimeImmutable::createFromTimestamp(123.456789);
echo $date->format('Y-m-d H:i:s.u') . PHP_EOL;
$date = $date->setMicrosecond(987654);
echo $date->format('Y-m-d H:i:s.u') . PHP_EOL;
?>

   
```

    1970-01-01 00:02:03.456789
    1970-01-01 00:02:03.987654

       

</div>

# See Also

DateTimeInterface::getMicrosecond
