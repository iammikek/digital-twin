<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getnow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getNow

Get number representing the current time

# Description

    float IntlCalendar::getNow()

    float intlcal_get_now()

The number of milliseconds that have passed since the reference date. This number is derived from the system time.

# Parameters

# Return Values

A `float` representing a number of milliseconds since the epoch, not counting leap seconds.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getNow`

</div>

```
<?php
$formatter = IntlDateFormatter::create('es_ES',
        IntlDateFormatter::FULL,
        IntlDateFormatter::FULL,
        'Europe/Madrid');

$val = IntlCalendar::getNow();

var_dump($val);
echo $formatter->format(IntlCalendar::getNow() / 1000.), "\n";


    
```

    float(1371425814666)
    lunes, 17 de junio de 2013 01:36:54 Hora de verano de Europa central

        

</div>
