<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::add

Returns a new object, with added amount of days, months, years, hours, minutes and seconds

# Description

    DateTimeImmutable DateTimeImmutable::add(DateInterval $interval)

Creates a new `DateTimeImmutable` object, and adds the specified `DateInterval` object to this, to represent the new value.

# Parameters

`interval`  
A `DateInterval` object

# Return Values

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::add` example

</div>

```
<?php
$date = new DateTimeImmutable('2000-01-01');
$newDate = $date->add(new DateInterval('P10D'));
echo $newDate->format('Y-m-d') . "\n";
?>

   
```

</div>

<div class="example">

<div class="title">

Further `DateTimeImmutable::add` examples

</div>

```
<?php
$date = new DateTimeImmutable('2000-01-01');
$newDate = $date->add(new DateInterval('PT10H30S'));
echo $newDate->format('Y-m-d H:i:s') . "\n";

$date = new DateTimeImmutable('2000-01-01');
$newDate = $date->add(new DateInterval('P7Y5M4DT4H3M2S'));
echo $newDate->format('Y-m-d H:i:s') . "\n";
?>

   
```

    2000-01-01 10:00:30
    2007-06-05 04:03:02

       

</div>

<div class="example">

<div class="title">

Beware when adding months

</div>

```
<?php
$date = new DateTimeImmutable('2000-12-31');
$interval = new DateInterval('P1M');

$newDate1 = $date->add($interval);
echo $newDate1->format('Y-m-d') . "\n";

$newDate2 = $newDate1->add($interval);
echo $newDate2->format('Y-m-d') . "\n";
?>

   
```

    2001-01-31
    2001-03-03

       

</div>

# See Also

DateTimeImmutable::sub

DateTimeImmutable::diff

DateTimeImmutable::modify

Date/Time Arithmetic
