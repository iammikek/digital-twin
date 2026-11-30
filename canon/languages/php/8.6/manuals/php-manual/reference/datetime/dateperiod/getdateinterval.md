<!-- Source: PHP Documentation, php/doc-en, reference/datetime/dateperiod/getdateinterval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DatePeriod::getDateInterval

Gets the interval

# Description

    DateInterval DatePeriod::getDateInterval()

Gets a `DateInterval` `object` representing the interval used for the period.

# Parameters

# Return Values

Returns a `DateInterval` `object`

# Examples

<div class="example">

<div class="title">

DatePeriod::getDateInterval example

</div>

```
<?php
$period = DatePeriod::createFromIso8601String('R7/2016-05-16T00:00:00Z/P1D');
$interval = $period->getDateInterval();
echo $interval->format('%d day');

   
```

    1 day

       

</div>

# See Also

DatePeriod::getStartDate

DatePeriod::getEndDate
