<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getleastmaximum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getLeastMaximum

Get the smallest local maximum for a field

# Description

    int IntlCalendar::getLeastMaximum(int $field)

    int intlcal_get_least_maximum(IntlCalendar $calendar, int $field)

Returns the smallest local maximum for a field. This should be a value smaller or equal to that returned by `IntlCalendar::getActualMaximum`, which is in its turn smaller or equal to that returned by `IntlCalendar::getMaximum`.

# Parameters

`calendar`  

`field`  

# Return Values

An `int` representing a field value in the fieldʼs unit.

# Examples

<div class="example">

<div class="title">

Maxima examples

</div>

```
<?php
ini_set('date.timezone', 'UTC');
ini_set('intl.default_locale', 'it_IT');

$cal = new IntlGregorianCalendar(2013, 3 /* April */, 6);
var_dump(
    $cal->getLeastMaximum(IntlCalendar::FIELD_DAY_OF_MONTH),  // 28
    $cal->getActualMaximum(IntlCalendar::FIELD_DAY_OF_MONTH), // 30
    $cal->getMaximum(IntlCalendar::FIELD_DAY_OF_MONTH)        // 31
);

    
```

    int(28)
    int(30)
    int(31)

        

</div>

# See Also

IntlCalendar::getActualMaximum, IntlCalendar::getMaximum, IntlCalendar::getGreatestMinimum
