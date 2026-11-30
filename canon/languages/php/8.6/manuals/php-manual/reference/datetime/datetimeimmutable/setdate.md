<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/setdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::setDate

Sets the date

# Description

    DateTimeImmutable DateTimeImmutable::setDate(int $year, int $month, int $day)

Returns a new DateTimeImmutable object with the current date of the DateTimeImmutable object set to the given date.

# Parameters

`year`  
Year of the date.

`month`  
Month of the date.

`day`  
Day of the date.

# Return Values

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::setDate` example

</div>

```
<?php
$date = new DateTimeImmutable();
$newDate = $date->setDate(2001, 2, 3);
echo $newDate->format('Y-m-d');

   
```

    2001-02-03

       

</div>

<div class="example">

<div class="title">

Values exceeding ranges are added to their parent values

</div>

```
<?php
$date = new DateTimeImmutable();

$newDate = $date->setDate(2001, 2, 28);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setDate(2001, 2, 29);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setDate(2001, 14, 3);
echo $newDate->format('Y-m-d') . "\n";

   
```

    2001-02-28
    2001-03-01
    2002-02-03

       

</div>

# See Also

DateTimeImmutable::setISODate

DateTimeImmutable::setTime
