<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/after.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::after

Whether this objectʼs time is after that of the passed object

# Description

    bool IntlCalendar::after(IntlCalendar $other)

    bool intlcal_after(IntlCalendar $calendar, IntlCalendar $other)

Returns whether this objectʼs time succeeds the argumentʼs time.

# Parameters

`calendar`  

`other`  
The calendar whose time will be checked against the primary objectʼs time.

# Return Values

Returns `true` if this objectʼs current time is after that of the `calendar` argumentʼs time. Returns `false` otherwise.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::after`

</div>

```
<?php
$cal1 = IntlCalendar::createInstance();
$cal2 = clone $cal1;

var_dump($cal1->after($cal2), //false
        $cal2->after($cal1)); //false

$cal1->roll(IntlCalendar::FIELD_MILLISECOND, true);

var_dump($cal1->after($cal2), //true
        $cal2->after($cal1)); //false


    
```

</div>
