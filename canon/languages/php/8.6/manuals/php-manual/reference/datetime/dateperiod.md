<!-- Source: PHP Documentation, php/doc-en, reference/datetime/dateperiod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a date period.

</div>

<div data-wrapper="1" role="class">

A date period allows iteration over a set of dates and times, recurring at regular intervals, over a given period.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DatePeriod

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

DatePeriod::EXCLUDE_START_DATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

DatePeriod::INCLUDE_END_DATE

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DateTimeInterface

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

start

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DateTimeInterface

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

current

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DateTimeInterface

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

end

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DateInterval

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

interval

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

recurrences

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

include_start_date

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

include_end_date

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`DatePeriod::EXCLUDE_START_DATE` `int`  
Exclude start date, used in `DatePeriod::__construct`.

`DatePeriod::INCLUDE_END_DATE` `int`  
Include end date, used in `DatePeriod::__construct`.

</div>

# Properties

<div data-wrapper="1" role="class">

`recurrences`  
The minimum amount of instances as returned by the iterator.

If the number of recurrences has been explicitly passed through the `recurrences` parameter in the constructor of the `DatePeriod` instance, then this property contains this value, *plus* one if the start date has not been disabled through `DatePeriod::EXCLUDE_START_DATE`, *plus* one if the end date has been enabled through `DatePeriod::INCLUDE_END_DATE`.

If the number of recurrences has not been explicitly passed, then this property contains the minimum number of returned instances. This would be `0`, *plus* one if the start date has not been disabled through `DatePeriod::EXCLUDE_START_DATE`, *plus* one if the end date has been enabled through `DatePeriod::INCLUDE_END_DATE`.

<div class="informalexample">

```
<?php
$start = new DateTime('2018-12-31 00:00:00');
$end   = new DateTime('2021-12-31 00:00:00');
$interval = new DateInterval('P1M');
$recurrences = 5;

// recurrences explicitly set through the constructor
$period = new DatePeriod($start, $interval, $recurrences, DatePeriod::EXCLUDE_START_DATE);
echo $period->recurrences, "\n";

$period = new DatePeriod($start, $interval, $recurrences);
echo $period->recurrences, "\n";

$period = new DatePeriod($start, $interval, $recurrences, DatePeriod::INCLUDE_END_DATE);
echo $period->recurrences, "\n";

// recurrences not set in the constructor
$period = new DatePeriod($start, $interval, $end);
echo $period->recurrences, "\n";

$period = new DatePeriod($start, $interval, $end, DatePeriod::EXCLUDE_START_DATE);
echo $period->recurrences, "\n";

         
```

```
5
6
7
1
0

         
```

</div>

See also DatePeriod::getRecurrences.

`include_end_date`  
Whether to include the end date in the set of recurring dates or not.

`include_start_date`  
Whether to include the start date in the set of recurring dates or not.

`start`  
The start date of the period.

`current`  
During iteration this will contain the current date within the period.

`end`  
The end date of the period.

`interval`  
An ISO 8601 repeating interval specification.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The class constants are now typed. |
| 8.2.0 | The `DatePeriod::INCLUDE_END_DATE` constant and include_end_date property have been added. |
| 8.0.0 | `DatePeriod` implements IteratorAggregate now. Previously, Traversable was implemented instead. |
