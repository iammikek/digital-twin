<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/gettimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getTimeZone

Get the objectʼs timezone

# Description

    IntlTimeZone IntlCalendar::getTimeZone()

    IntlTimeZone intlcal_get_time_zone(IntlCalendar $calendar)

Returns the `IntlTimeZone` object associated with this calendar.

# Parameters

`calendar`  

# Return Values

An `IntlTimeZone` object corresponding to the one used internally in this object. Returns `false` on failure.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getTimeZone`

</div>

```
<?php
ini_set('date.timezone', 'Europe/Lisbon');
ini_set('intl.default_locale', 'en_US');

$cal = IntlCalendar::createInstance();
print_r($cal->getTimeZone());

$cal->setTimeZone('UTC');
print_r($cal->getTimeZone());

$cal = IntlCalendar::fromDateTime('2012-01-01 00:00:00 GMT+03:33');
print_r($cal->getTimeZone());


    
```

    IntlTimeZone Object
    (
        [valid] => 1
        [id] => Europe/Lisbon
        [rawOffset] => 0
        [currentOffset] => 3600000
    )
    IntlTimeZone Object
    (
        [valid] => 1
        [id] => UTC
        [rawOffset] => 0
        [currentOffset] => 0
    )
    IntlTimeZone Object
    (
        [valid] => 1
        [id] => GMT+03:33
        [rawOffset] => 12780000
        [currentOffset] => 12780000
    )

        

</div>

# See Also

IntlCalendar::setTimeZone, IntlCalendar::createInstance, IntlGregorianCalendar::\_\_construct
