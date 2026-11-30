<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/get-calendar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getCalendar

datefmt_get_calendar

Get the calendar type used for the IntlDateFormatter

# Description

    int IntlDateFormatter::getCalendar()

    int datefmt_get_calendar(IntlDateFormatter $formatter)

# Parameters

`formatter`  
The formatter resource

# Return Values

The [calendar type](#intl.intldateformatter-constants.calendartypes) being used by the formatter. Either `IntlDateFormatter::TRADITIONAL` or `IntlDateFormatter::GREGORIAN`. Returns `false` on failure.

# Examples

<div class="example">

<div class="title">

`datefmt_get_calendar` example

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
echo 'calendar of the formatter is : ' . datefmt_get_calendar($fmt);
datefmt_set_calendar($fmt, IntlDateFormatter::TRADITIONAL);
echo 'Now calendar of the formatter is : ' . datefmt_get_calendar($fmt);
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
echo 'calendar of the formatter is : ' . $fmt->getCalendar();
$fmt->setCalendar(IntlDateFormatter::TRADITIONAL);
echo 'Now calendar of the formatter is : ' . $fmt->getCalendar();

?>

    
```

</div>

<div class="example">

<div class="title">

Example of invalid locale handling

</div>

```
<?php
try {
    $fmt = new IntlDateFormatter(
        'invalid_locale',
        IntlDateFormatter::FULL,
        IntlDateFormatter::FULL,
        'dunno',
        IntlDateFormatter::GREGORIAN,
    );
    $cal = $fmt->getCalendar();
} catch (\Error $e) {
    // ...
}
?>

    
```

</div>

             
    calendar of the formatter is : 1
    Now calendar of the formatter is : 0

         

# See Also

`datefmt_get_calendar_object`, `datefmt_set_calendar`, `datefmt_create`
