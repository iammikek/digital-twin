<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getType

Get the calendar type

# Description

    string IntlCalendar::getType()

    string intlcal_get_type(IntlCalendar $calendar)

A string describing the type of this calendar. This is one of the [valid values](#intlcalendar.getkeywordvaluesforlocale) for the calendar keyword value `'calendar'`.

# Parameters

`calendar`  

# Return Values

A `string` representing the calendar type, such as `'gregorian'`, `'islamic'`, etc.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getType`

</div>

```
<?php
ini_set('date.timezone', 'Europe/Lisbon');
ini_set('intl.default_locale', 'en_US');

$cal = IntlCalendar::createInstance(NULL, '@calendar=ethiopic-amete-alem');
var_dump($cal->getType());

$cal = new IntlGregorianCalendar();
var_dump($cal->getType());


    
```

    string(19) "ethiopic-amete-alem"
    string(9) "gregorian"

        

</div>
