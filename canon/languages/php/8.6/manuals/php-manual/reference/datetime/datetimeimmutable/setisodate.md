<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/setisodate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::setISODate

Sets the ISO date

# Description

    DateTimeImmutable DateTimeImmutable::setISODate(int $year, int $week, [int $dayOfWeek = 1])

Returns a new DateTimeImmutable object with the date set according to the ISO 8601 standard - using weeks and day offsets rather than specific dates.

# Parameters

`year`  
Year of the date.

`week`  
Week of the date.

`dayOfWeek`  
Offset from the first day of the week.

# Return Values

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::setISODate` example

</div>

```
<?php

$date = new DateTimeImmutable();

$newDate = $date->setISODate(2008, 2);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setISODate(2008, 2, 7);
echo $newDate->format('Y-m-d') . "\n";

   
```

    2008-01-07
    2008-01-13

       

```
<?php

$date = date_create();

date_isodate_set($date, 2008, 2);
echo date_format($date, 'Y-m-d') . "\n";

date_isodate_set($date, 2008, 2, 7);
echo date_format($date, 'Y-m-d') . "\n";

   
```

    2008-01-07
    2008-01-13

       

</div>

<div class="example">

<div class="title">

Values exceeding ranges are added to their parent values

</div>

```
<?php

$date = new DateTimeImmutable();

$newDate = $date->setISODate(2008, 2, 7);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setISODate(2008, 2, 8);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setISODate(2008, 53, 7);
echo $newDate->format('Y-m-d') . "\n";

   
```

    2008-01-13
    2008-01-14
    2009-01-04

       

</div>

<div class="example">

<div class="title">

Finding the month a week is in

</div>

```
<?php

$date = new DateTimeImmutable();
$newDate = $date->setISODate(2008, 14);
echo $newDate->format('n');

   
```

    3

       

</div>

# See Also

DateTimeImmutable::setDate

DateTimeImmutable::setTime
