<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getactualmaximum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getActualMaximum

The maximum value for a field, considering the objectʼs current time

# Description

    int IntlCalendar::getActualMaximum(int $field)

    int intlcal_get_actual_maximum(IntlCalendar $calendar, int $field)

Returns a fieldʼs relative maximum value around the current time. The exact semantics vary by field, but in the general case this is the value that would be obtained if one would set the field value into the [smallest relative maximum](#intlcalendar.getleastmaximum) for the field and would increment it until reaching the [global maximum](#intlcalendar.getmaximum) or the field value wraps around, in which the value returned would be the global maximum or the value before the wrapping, respectively.

For instance, in the gregorian calendar, the actual maximum value for the [day of month](#intlcalendar.constants.field-day-of-month) would vary between `28` and `31`, depending on the month and year of the current time.

# Parameters

`calendar`  

`field`  

# Return Values

An `int` representing the maximum value in the units associated with the given `field`.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getActualMaximum`

</div>

```
<?php
ini_set('date.timezone', 'Europe/Lisbon');

$cal = IntlCalendar::fromDateTime('2013-02-15');
var_dump($cal->getActualMaximum(IntlCalendar::FIELD_DAY_OF_MONTH)); //28

$cal->add(IntlCalendar::FIELD_EXTENDED_YEAR, -1);
var_dump($cal->getActualMaximum(IntlCalendar::FIELD_DAY_OF_MONTH)); //29

    
```

    int(28)
    int(29)

        

</div>

# See Also

IntlCalendar::getMaximum, IntlCalendar::getLeastMaximum, IntlCalendar::getActualMinimum
