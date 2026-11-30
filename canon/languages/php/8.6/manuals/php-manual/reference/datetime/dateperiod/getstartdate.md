<!-- Source: PHP Documentation, php/doc-en, reference/datetime/dateperiod/getstartdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DatePeriod::getStartDate

Gets the start date

# Description

    DateTimeInterface DatePeriod::getStartDate()

Gets the start date of the period.

# Parameters

# Return Values

Returns a `DateTimeImmutable` `object` when the `DatePeriod` is initialized with a `DateTimeImmutable` `object` as the `start` parameter.

Returns a `DateTime` `object` otherwise.

# Examples

<div class="example">

<div class="title">

DatePeriod::getStartDate example

</div>

```
<?php
$period = DatePeriod::createFromIso8601String('R7/2016-05-16T00:00:00Z/P1D');
$start = $period->getStartDate();
echo $start->format(DateTime::ISO8601);

   
```

    2016-05-16T00:00:00+0000

       

</div>

# See Also

DatePeriod::getEndDate

DatePeriod::getDateInterval
