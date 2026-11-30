<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/settimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::setTimeZone

Set the timezone used by this calendar

# Description

    bool IntlCalendar::setTimeZone(IntlTimeZone $timezone)

    bool intlcal_set_time_zone(IntlCalendar $calendar, IntlTimeZone $timezone)

Defines a new timezone for this calendar. The time represented by the object is preserved to the detriment of the field values.

# Parameters

`calendar`  

`timezone`  
The new timezone to be used by this calendar. It can be specified in the following ways:

# Return Values

Returns `true` on success and `false` on failure.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::setTimeZone`

</div>

```
<?php
ini_set('date.timezone', 'Europe/Lisbon');
ini_set('intl.default_locale', 'es_ES');

$cal = new IntlGregorianCalendar(2013, 5 /* May */, 1, 12, 0, 0);

echo IntlDateFormatter::formatObject($cal, IntlDateFormatter::FULL), "\n";
echo "(instant {$cal->getTime()})\n";

$cal->setTimeZone(IntlTimeZone::getGMT());
echo IntlDateFormatter::formatObject($cal, IntlDateFormatter::FULL), "\n";
echo "(instant {$cal->getTime()})\n";

$cal->setTimeZone('GMT+03:33');
echo IntlDateFormatter::formatObject($cal, IntlDateFormatter::FULL), "\n";
echo "(instant {$cal->getTime()})\n";


    
```

    sábado, 1 de junio de 2013 12:00:00 Hora de verano de Europa occidental
    (instant 1370084400000)
    sábado, 1 de junio de 2013 11:00:00 GMT
    (instant 1370084400000)
    sábado, 1 de junio de 2013 14:33:00 GMT+03:33
    (instant 1370084400000)

        

</div>
