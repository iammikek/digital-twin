<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/set-calendar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::setCalendar

datefmt_set_calendar

Sets the calendar type used by the formatter

# Description

    bool IntlDateFormatter::setCalendar(IntlCalendar $calendar)

    bool datefmt_set_calendar(IntlDateFormatter $formatter, IntlCalendar $calendar)

Sets the calendar or calendar type used by the formatter.

# Parameters

`formatter`  
The formatter resource.

`calendar`  
This can either be: the [calendar type](#intl.intldateformatter-constants.calendartypes) to use (default is `IntlDateFormatter::GREGORIAN`, which is also used if `null` is specified) or an `IntlCalendar` object.

Any `IntlCalendar` object passed in will be cloned; no modifications will be made to the argument object.

The timezone of the formatter will only be kept if an `IntlCalendar` object is not passed, otherwise the new timezone will be that of the passed object.

# Return Values

# Changelog

| Version         | Description                                          |
|-----------------|------------------------------------------------------|
| PECL intl 3.0.0 | It became possible to pass an `IntlCalendar` object. |

# Examples

<div class="example">

<div class="title">

`datefmt_set_calendar` example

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

        
    calendar of the formatter is : 1
    Now calendar of the formatter is : 0

       

<div class="example">

<div class="title">

Example with `IntlCalendar` argument

</div>

```
<?php
$time = strtotime("2013-03-03 00:00:00 UTC");
$formatter = IntlDateFormatter::create("en_US", NULL, NULL, "Europe/Amsterdam");

echo "before: ", $formatter->format($time), "\n";

/* note that the calendar's locale is not used! */
$formatter->setCalendar(IntlCalendar::createInstance(
               "America/New_York", "pt_PT@calendar=islamic"));

echo "after:  ", $formatter->format($time), "\n";


   
```

    before: Sunday, March 3, 2013 at 1:00:00 AM Central European Standard Time
    after:  Saturday, Rabiʻ II 20, 1434 at 7:00:00 PM Eastern Standard Time


       

</div>

# See Also

`datefmt_get_calendar`, `datefmt_get_calendar_object`, `datefmt_create`
