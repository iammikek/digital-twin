<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/modify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::modify

Creates a new object with modified timestamp

# Description

    DateTimeImmutable DateTimeImmutable::modify(string $modifier)

Creates a new `DateTimeImmutable` object with modified timestamp. The original object is not modified.

# Parameters

`modifier`  

# Return Values

Returns `DateTimeImmutable` on success.

# Errors/Exceptions

If an invalid Date/Time string is passed, DateMalformedStringException is thrown. Previous to PHP 8.3, this was a warning.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now has a tentative return type of `DateTimeImmutable`. Previously it was `DateTimeImmutablefalse`. |
| 8.3.0 | DateTimeImmutable::modify now throws DateMalformedStringException if an invalid string is passed. Previously, it returned `false`, and a warning was emitted. |

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::modify` example

</div>

```
<?php
$date = new DateTimeImmutable('2006-12-12');
$newDate = $date->modify('+1 day');
echo $newDate->format('Y-m-d');

   
```

    2006-12-13

       

</div>

<div class="example">

<div class="title">

Beware when adding or subtracting months

</div>

```
<?php
$date = new DateTimeImmutable('2000-12-31');

$newDate1 = $date->modify('+1 month');
echo $newDate1->format('Y-m-d') . "\n";

$newDate2 = $newDate1->modify('+1 month');
echo $newDate2->format('Y-m-d') . "\n";

   
```

    2001-01-31
    2001-03-03

       

</div>

# See Also

DateTimeImmutable::add

DateTimeImmutable::sub

DateTimeImmutable::setDate

DateTimeImmutable::setISODate

DateTimeImmutable::setTime

DateTimeImmutable::setTimestamp
