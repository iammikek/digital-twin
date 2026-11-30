<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/setdatetime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::setDateTime

Set a date and time fields

# Description

    void IntlCalendar::setDateTime(int $year, int $month, int $dayOfMonth, int $hour, int $minute, [int $second = null])

Sets a date and time fields to the given value.

# Parameters

`year`  
The new value for `IntlCalendar::FIELD_YEAR`.

`month`  
The new value for `IntlCalendar::FIELD_MONTH`. The month sequence is zero-based, i.e., January is represented by 0, February by 1, …, December is 11 and Undecember (if the calendar has it) is 12.

`dayOfMonth`  
The new value for `IntlCalendar::FIELD_DAY_OF_MONTH`.

`hour`  
The new value for `IntlCalendar::FIELD_HOUR_OF_DAY`.

`minute`  
The new value for `IntlCalendar::FIELD_MINUTE`.

`second`  
The new value for `IntlCalendar::FIELD_SECOND`.

# Return Values

# Examples

<div class="example">

<div class="title">

`IntlCalendar::setDateTime` example

</div>

```
<?php
$intlCal = IntlCalendar::createInstance('UTC');

$intlCal->setDateTime(2012, 1, 29, 23, 58);
?>

    
```

</div>
