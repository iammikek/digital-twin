<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/gettime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getTime

Get time currently represented by the object

# Description

    float IntlCalendar::getTime()

    float intlcal_get_time(IntlCalendar $calendar)

Returns the time associated with this object, expressed as the number of milliseconds since the epoch.

# Parameters

`calendar`  

# Return Values

A `float` representing the number of milliseconds elapsed since the reference time (1 Jan 1970 00:00:00 UTC),

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getTime`

</div>

```
<?php
ini_set('date.timezone', 'Europe/Lisbon');
ini_set('intl.default_locale', 'en_US');

$cal = new IntlGregorianCalendar(2013, 4 /* May */, 1, 0, 0, 0);
$time = $cal->getTime();
var_dump($time, $time / 1000 == strtotime('2013-05-01 00:00:00')); //true

    
```

    float(1367362800000)
    bool(true)

        

</div>

# See Also

IntlCalendar::getNow
