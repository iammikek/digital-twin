<!-- Source: PHP Documentation, php/doc-en, reference/datetime/dateperiod/getrecurrences.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DatePeriod::getRecurrences

Gets the number of recurrences

# Description

    int DatePeriod::getRecurrences()

Get the number of recurrences.

# Parameters

# Return Values

The number of recurrences as set by explicitly passing the `$recurrences` to the constructor of the `DatePeriod` class, or `null` otherwise.

# Examples

<div class="example">

<div class="title">

Different values for DatePeriod::getRecurrences

</div>

```
<?php
$start = new DateTime('2018-12-31 00:00:00');
$end   = new DateTime('2021-12-31 00:00:00');
$interval = new DateInterval('P1M');
$recurrences = 5;

// recurrences explicitly set through the constructor
$period = new DatePeriod($start, $interval, $recurrences, DatePeriod::EXCLUDE_START_DATE);
echo $period->getRecurrences(), "\n";

$period = new DatePeriod($start, $interval, $recurrences);
echo $period->getRecurrences(), "\n";

$period = new DatePeriod($start, $interval, $recurrences, DatePeriod::INCLUDE_END_DATE);
echo $period->getRecurrences(), "\n\n";

// recurrences not set in the constructor
$period = new DatePeriod($start, $interval, $end);
var_dump($period->getRecurrences());

$period = new DatePeriod($start, $interval, $end, DatePeriod::EXCLUDE_START_DATE);
var_dump($period->getRecurrences());

    
```

```
5
5
5

NULL
NULL

    
```

</div>

# See Also

DatePeriod::\$recurrences
