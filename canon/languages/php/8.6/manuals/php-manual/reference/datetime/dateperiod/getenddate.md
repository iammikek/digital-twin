<!-- Source: PHP Documentation, php/doc-en, reference/datetime/dateperiod/getenddate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DatePeriod::getEndDate

Gets the end date

# Description

    DateTimeInterface DatePeriod::getEndDate()

Gets the end date of the period.

# Parameters

# Return Values

Returns `null` if the `DatePeriod` does not have an end date. For example, when initialized with the `recurrences` parameter, or the `isostr` parameter without an end date.

Returns a `DateTimeImmutable` `object` when the `DatePeriod` is initialized with a `DateTimeImmutable` `object` as the `end` parameter.

Returns a cloned `DateTime` `object` representing the end date otherwise.

# Examples

<div class="example">

<div class="title">

DatePeriod::getEndDate example

</div>

```
<?php
$period = new DatePeriod(
    new DateTime('2016-05-16T00:00:00Z'),
    new DateInterval('P1D'),
    new DateTime('2016-05-20T00:00:00Z')
);
$start = $period->getEndDate();
echo $start->format(DateTime::ISO8601);

   
```

    2016-05-20T00:00:00+0000

       

</div>

<div class="example">

<div class="title">

DatePeriod::getEndDate without an end date

</div>

```
<?php
$period = new DatePeriod(
    new DateTime('2016-05-16T00:00:00Z'),
    new DateInterval('P1D'),
    7
);
var_dump($period->getEndDate());

   
```

    NULL

       

</div>

# See Also

DatePeriod::getStartDate

DatePeriod::getDateInterval
