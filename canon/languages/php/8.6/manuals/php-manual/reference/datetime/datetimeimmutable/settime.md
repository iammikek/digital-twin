<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/settime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::setTime

Sets the time

# Description

    DateTimeImmutable DateTimeImmutable::setTime(int $hour, int $minute, [int $second = 0], [int $microsecond = 0])

Returns a new DateTimeImmutable object with the time set to the given time.

# Parameters

`hour`  
Hour of the time.

`minute`  
Minute of the time.

`second`  
Second of the time.

`microsecond`  
Microsecond of the time.

# Return Values

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |
| 8.1.0 | The behaviour with double existing hours (during the fall-back DST transition) changed. Previously PHP would pick the second occurrence (after the DST transition), instead of the first occurrence (before DST transition). |
| 7.1.0 | The `microsecond` parameter was added. |

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::setTime` example

</div>

```
<?php
$date = new DateTimeImmutable('2001-01-01');

$newDate = $date->setTime(14, 55);
echo $newDate->format('Y-m-d H:i:s') . "\n";

$newDate = $date->setTime(14, 55, 24);
echo $newDate->format('Y-m-d H:i:s') . "\n";
?>

   
```

    2001-01-01 14:55:00
    2001-01-01 14:55:24

       

</div>

<div class="example">

<div class="title">

Values exceeding ranges are added to their parent values

</div>

```
<?php
$date = new DateTimeImmutable('2001-01-01');

$newDate = $date->setTime(14, 55, 24);
echo $newDate->format('Y-m-d H:i:s') . "\n";

$newDate = $date->setTime(14, 55, 65);
echo $newDate->format('Y-m-d H:i:s') . "\n";

$newDate = $date->setTime(14, 65, 24);
echo $newDate->format('Y-m-d H:i:s') . "\n";

$newDate = $date->setTime(25, 55, 24);
echo $newDate->format('Y-m-d H:i:s') . "\n";
?>

   
```

    2001-01-01 14:55:24
    2001-01-01 14:56:05
    2001-01-01 15:05:24
    2001-01-02 01:55:24

       

</div>

# See Also

DateTimeImmutable::setDate

DateTimeImmutable::setISODate
