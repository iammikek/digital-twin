<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/gettimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getTimeZone

datefmt_get_timezone

Get formatterʼs timezone

# Description

    IntlTimeZone IntlDateFormatter::getTimeZone()

    IntlTimeZone datefmt_get_timezone(IntlDateFormatter $formatter)

Returns an `IntlTimeZone` object representing the timezone that will be used by this object to format dates and times. When formatting `IntlCalendar` and `DateTime` objects with this `IntlDateFormatter`, the timezone used will be the one returned by this method, not the one associated with the objects being formatted.

# Parameters

# Return Values

The associated `IntlTimeZone` object.

# Examples

<div class="example">

<div class="title">

`IntlDateFormatter::getTimeZone` examples

</div>

```
<?php

$madrid = IntlDateFormatter::create(NULL, NULL, NULL, 'Europe/Madrid');
$lisbon = IntlDateFormatter::create(NULL, NULL, NULL, 'Europe/Lisbon');

var_dump($madrid->getTimezone());
echo $madrid->getTimezone()->getDisplayName(
        false, IntlTimeZone::DISPLAY_GENERIC_LOCATION, "en_US"), "\n";
echo $lisbon->getTimeZone()->getId(), "\n";
//The id can also be retrieved with ->getTimezoneId()
echo $lisbon->getTimeZoneId(), "\n";


    
```

    object(IntlTimeZone)#4 (4) {
      ["valid"]=>
      bool(true)
      ["id"]=>
      string(13) "Europe/Madrid"
      ["rawOffset"]=>
      int(3600000)
      ["currentOffset"]=>
      int(7200000)
    }
    Spain Time
    Europe/Lisbon
    Europe/Lisbon


        

</div>

# See Also

`IntlDateFormatter::getTimeZoneId`, `IntlDateFormatter::setTimeZone`, `IntlTimeZone`
