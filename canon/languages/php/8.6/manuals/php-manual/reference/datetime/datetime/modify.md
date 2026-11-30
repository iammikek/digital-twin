<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/modify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::modify

date_modify

Alters the timestamp

# Description

    DateTime DateTime::modify(string $modifier)

    DateTime date_modify(DateTime $object, string $modifier)

Alter the timestamp of a DateTime object by incrementing or decrementing in a format accepted by `DateTimeImmutable::__construct`.

# Parameters

`modifier`  

# Return Values

Returns `DateTime` on success.

# Errors/Exceptions

Object Oriented API only: If an invalid Date/Time string is passed, DateMalformedStringException is thrown.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now has a tentative return type of `DateTime`. Previously it was `DateTimefalse`. |
| 8.3.0 | DateTime::modify now throws DateMalformedStringException if an invalid string is passed. Previously, it returned `false`, and a warning was emitted. `date_modify` has not been changed. |

# Examples

<div class="example">

<div class="title">

`DateTime::modify` example

</div>

```
<?php
$date = new DateTime('2006-12-12');
$date->modify('+1 day');
echo $date->format('Y-m-d');

   
```

    2006-12-13

       

```
<?php
$date = date_create('2006-12-12');
date_modify($date, '+1 day');
echo date_format($date, 'Y-m-d');

   
```

    2006-12-13

       

</div>

<div class="example">

<div class="title">

Beware when adding or subtracting months

</div>

```
<?php
$date = new DateTime('2000-12-31');

$date->modify('+1 month');
echo $date->format('Y-m-d') . "\n";

$date->modify('+1 month');
echo $date->format('Y-m-d') . "\n";

   
```

    2001-01-31
    2001-03-03

       

</div>

<div class="example">

<div class="title">

All formats of Date and Time are supported

</div>

```
<?php
$date = new DateTime('2020-12-31');

$date->modify('July 1st, 2023');
echo $date->format('Y-m-d H:i') . "\n";

$date->modify('Monday next week');
echo $date->format('Y-m-d H:i') . "\n";

$date->modify('17:30');
echo $date->format('Y-m-d H:i') . "\n";

   
```

    2023-07-01 00:00
    2023-07-03 00:00
    2023-07-03 17:30

       

</div>

# See Also

strtotime

DateTimeImmutable::modify

DateTime::add

DateTime::sub

DateTime::setDate

DateTime::setISODate

DateTime::setTime

DateTime::setTimestamp
