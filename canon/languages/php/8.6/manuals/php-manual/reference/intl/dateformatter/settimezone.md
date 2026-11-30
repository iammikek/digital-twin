<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/settimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::setTimeZone

datefmt_set_timezone

Sets formatterʼs timezone

# Description

    bool IntlDateFormatter::setTimeZone(IntlTimeZone $timezone)

    bool datefmt_set_timezone(IntlDateFormatter $formatter, IntlTimeZone $timezone)

Sets the timezone used for the IntlDateFormatter. object.

# Parameters

`formatter`  
The formatter resource.

`timezone`  
The timezone to use for this formatter. This can be specified in the following forms:

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | This function now returns `true` on success; previously it returns `null`. |

# Examples

<div class="example">

<div class="title">

`IntlDateFormatter::setTimeZone` examples

</div>

```
<?php
ini_set('date.timezone', 'Europe/Amsterdam');

$formatter = IntlDateFormatter::create(NULL, NULL, NULL, "UTC");

$formatter->setTimeZone(NULL);
echo "NULL\n    ", $formatter->getTimeZone()->getId(), "\n";

$formatter->setTimeZone(IntlTimeZone::createTimeZone('Europe/Lisbon'));
echo "IntlTimeZone\n    ", $formatter->getTimeZone()->getId(), "\n";

$formatter->setTimeZone(new DateTimeZone('Europe/Paris'));
echo "DateTimeZone\n    ", $formatter->getTimeZone()->getId(), "\n";

$formatter->setTimeZone('Europe/Rome');
echo "String\n    ", $formatter->getTimeZone()->getId(), "\n";

$formatter->setTimeZone('GMT+00:30');
print_r($formatter->getTimeZone());


    
```

    NULL
        Europe/Amsterdam
    IntlTimeZone
        Europe/Lisbon
    DateTimeZone
        Europe/Paris
    String
        Europe/Rome
    IntlTimeZone Object
    (
        [valid] => 1
        [id] => GMT+00:30
        [rawOffset] => 1800000
        [currentOffset] => 1800000
    )


        

</div>

# See Also

`IntlDateFormatter::getTimeZone`
