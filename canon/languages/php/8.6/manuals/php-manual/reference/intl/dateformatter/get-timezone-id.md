<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/get-timezone-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getTimeZoneId

datefmt_get_timezone_id

Get the timezone-id used for the IntlDateFormatter

# Description

    string IntlDateFormatter::getTimeZoneId()

    string datefmt_get_timezone_id(IntlDateFormatter $formatter)

Get the timezone-id used for the IntlDateFormatter.

# Parameters

`formatter`  
The formatter resource.

# Return Values

ID string for the time zone used by this formatter, .

# Examples

<div class="example">

<div class="title">

`datefmt_get_timezone_id` example

</div>

```
<?php
$fmt = datefmt_create(
    'en_US',
    IntlDateFormatter::FULL,
    IntlDateFormatter::FULL,
    'America/Los_Angeles',
    IntlDateFormatter::GREGORIAN
);
echo 'timezone_id of the formatter is: ' . datefmt_get_timezone_id($fmt) . "\n";
datefmt_set_timezone($fmt, 'Europe/Madrid');
echo 'Now timezone_id of the formatter is: ' . datefmt_get_timezone_id($fmt);

?>

    
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new IntlDateFormatter(
    'en_US',
    IntlDateFormatter::FULL,
    IntlDateFormatter::FULL,
    'America/Los_Angeles',
    IntlDateFormatter::GREGORIAN
);
echo 'timezone_id of the formatter is: ' . $fmt->getTimezoneId() . "\n";
$fmt->setTimezone('Europe/Madrid');
echo 'Now timezone_id of the formatter is: ' . $fmt->getTimezoneId();

?>

    
```

</div>

    timezone_id of the formatter is: America/Los_Angeles
    Now timezone_id of the formatter is: Europe/Madrid

      

# See Also

`datefmt_set_timezone`, `datefmt_create`
