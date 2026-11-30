<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/getcalendarobject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getCalendarObject

datefmt_get_calendar_object

Get copy of formatterʼs calendar object

# Description

    IntlCalendar IntlDateFormatter::getCalendarObject()

    IntlCalendar datefmt_get_calendar_object(IntlDateFormatter $formatter)

Obtain a copy of the calendar object used internally by this formatter. This calendar will have a type (as in gregorian, japanese, buddhist, roc, persian, islamic, etc.) and a timezone that match the type and timezone used by the formatter. The date/time of the object is unspecified.

# Parameters

# Return Values

A copy of the internal calendar object used by this formatter, or `null` if none has been set, .

# Examples

<div class="example">

<div class="title">

`IntlDateFormatter::getCalendarObject` example

</div>

```
<?php
$formatter = IntlDateFormatter::create(
    "fr_FR@calendar=islamic", 
    NULL,
    NULL,
    "GMT-01:00",
    IntlDateFormatter::TRADITIONAL
);

$cal = $formatter->getCalendarObject();

var_dump(
    $cal->getType(),
    $cal->getTimeZone(),
    $cal->getLocale(Locale::VALID_LOCALE)
);


    
```

    string(7) "islamic"
    object(IntlTimeZone)#3 (4) {
      ["valid"]=>
      bool(true)
      ["id"]=>
      string(9) "GMT-01:00"
      ["rawOffset"]=>
      int(-3600000)
      ["currentOffset"]=>
      int(-3600000)
    }
    string(5) "fr_FR"

        

</div>

# See Also

`IntlDateFormatter::getCalendar`, `IntlDateFormatter::setCalendar`, `IntlCalendar`
