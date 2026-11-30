<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/sub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::sub

Subtracts an amount of days, months, years, hours, minutes and seconds

# Description

    DateTimeImmutable DateTimeImmutable::sub(DateInterval $interval)

Returns a new `DateTimeImmutable` object, with the specified `DateInterval` object subtracted from the specified DateTimeImmutable object.

# Parameters

`interval`  
A `DateInterval` object

# Return Values

# Errors/Exceptions

If an unsupported operation is attempted, such as using a `DateInterval` object representing relative time specifications such as `next weekday`, a DateInvalidOperationException is thrown.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Now throws a DateInvalidOperationException instead of a warning when an unsupported operation is attempted. |

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::sub` example

</div>

```
<?php
$date = new DateTimeImmutable('2000-01-20');
$newDate = $date->sub(new DateInterval('P10D'));
echo $newDate->format('Y-m-d') . "\n";
?>

   
```

    2000-01-10

       

</div>

<div class="example">

<div class="title">

Further `DateTimeImmutable::sub` examples

</div>

```
<?php
$date = new DateTimeImmutable('2000-01-20');
$newDate = $date->sub(new DateInterval('PT10H30S'));
echo $newDate->format('Y-m-d H:i:s') . "\n";

$date = new DateTimeImmutable('2000-01-20');
$newDate = $date->sub(new DateInterval('P7Y5M4DT4H3M2S'));
echo $newDate->format('Y-m-d H:i:s') . "\n";
?>

   
```

    2000-01-19 13:59:30
    1992-08-15 19:56:58

       

</div>

<div class="example">

<div class="title">

Beware when subtracting months

</div>

```
<?php
$date = new DateTimeImmutable('2001-04-30');
$interval = new DateInterval('P1M');

$newDate1 = $date->sub($interval);
echo $newDate1->format('Y-m-d') . "\n";

$newDate2 = $newDate1->sub($interval);
echo $newDate2->format('Y-m-d') . "\n";
?>

   
```

    2001-03-30
    2001-03-02

       

</div>

# See Also

DateTimeImmutable::add

DateTimeImmutable::diff

DateTimeImmutable::modify

Date/Time Arithmetic
