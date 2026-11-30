<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/isequivalentto.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::isEquivalentTo

Whether another calendar is equal but for a different time

# Description

    bool IntlCalendar::isEquivalentTo(IntlCalendar $other)

    bool intlcal_is_equivalent_to(IntlCalendar $calendar, IntlCalendar $other)

Returns whether this and the given object are equivalent for all purposes except as to the time they have set. The locales do not have to match, as long as no change in behavior results from such mismatch. This includes the [timezone](#intlcalendar.gettimezone), whether the [lenient mode](#intlcalendar.islenient) is set, the [repeated](#intlcalendar.getrepeatedwalltimeoption) and [skipped](#intlcalendar.getskippedwalltimeoption) wall time settings, the [days of the week when the weekend starts and ceases](#intlcalendar.getdayofweektype) and the [times where such transitions occur](#intlcalendar.getweekendtransition). It may also include other calendar specific settings, such as the Gregorian/Julian transition instant.

# Parameters

`calendar`  

`other`  
The other calendar against which the comparison is to be made.

# Return Values

Assuming there are no argument errors, returns `true` if the calendars are equivalent except possibly for their set time.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::isEquivalentTo`

</div>

```
<?php
$cal1 = IntlCalendar::createInstance('Europe/Lisbon', 'pt_PT');
$cal2 = IntlCalendar::createInstance('Europe/Lisbon', 'es_ES');
$cal2->clear();

var_dump($cal1->isEquivalentTo($cal2)); // true

$cal3 = IntlCalendar::createInstance('Europe/Lisbon', 'en_US');
var_dump($cal1->isEquivalentTo($cal3)); // false
var_dump($cal1->getFirstDayOfWeek(),    // 2 (Monday)
$cal3->getFirstDayOfWeek());            // 1 (Sunday)

    
```

    bool(true)
    bool(false)
    int(2)
    int(1)

        

</div>

# See Also

IntlCalendar::equals
