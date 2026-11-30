<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/todatetime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::toDateTime

Convert an IntlCalendar into a DateTime object

# Description

    DateTime IntlCalendar::toDateTime()

    DateTime intlcal_to_date_time(IntlCalendar $calendar)

Create a `DateTime` object that represents the same instant (up to second precision, with a rounding error of less than 1 second) and has an analog timezone to this object (the difference being `DateTime`ʼs timezone will be backed by PHPʼs timezone while `IntlCalendar`ʼs timezone is backed by ICUʼs).

# Parameters

`calendar`  

# Return Values

A `DateTime` object with the same timezone as this object (though using PHPʼs database instead of ICUʼs) and the same time, except for the smaller precision (second precision instead of millisecond). Returns `false` on failure.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::toDateTime`

</div>

```
<?php
ini_set('date.timezone', 'UTC');
ini_set('intl.default_locale', 'pt_PT');

$cal = IntlCalendar::createInstance('Europe/Lisbon'); //current time

$dt = $cal->toDateTime();
print_r($dt);


    
```

    DateTime Object
    (
        [date] => 2013-07-02 00:29:13
        [timezone_type] => 3
        [timezone] => Europe/Lisbon
    )

        

</div>

# See Also

IntlCalendar::fromDateTime, IntlCalendar::getTime, IntlCalendar::createInstance, DateTime::\_\_construct
