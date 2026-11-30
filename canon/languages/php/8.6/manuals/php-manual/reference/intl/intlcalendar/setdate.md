<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/setdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::setDate

Set a date fields

# Description

    void IntlCalendar::setDate(int $year, int $month, int $dayOfMonth)

Sets a date fields to the given value.

# Parameters

`year`  
The new value for `IntlCalendar::FIELD_YEAR`.

`month`  
The new value for `IntlCalendar::FIELD_MONTH`. The month sequence is zero-based, i.e., January is represented by 0, February by 1, …, December is 11 and Undecember (if the calendar has it) is 12.

`dayOfMonth`  
The new value for `IntlCalendar::FIELD_DAY_OF_MONTH`.

# Return Values

# Examples

<div class="example">

<div class="title">

`IntlCalendar::setDate` example

</div>

```
<?php
$intlCal = IntlCalendar::createInstance('UTC');

$intlCal->setDate(2012, 1, 29);
?>

    
```

</div>
