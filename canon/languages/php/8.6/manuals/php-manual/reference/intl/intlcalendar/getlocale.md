<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getlocale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getLocale

Get the locale associated with the object

# Description

    string IntlCalendar::getLocale(int $type)

    string intlcal_get_locale(IntlCalendar $calendar, int $type)

Returns the locale used by this calendar object.

# Parameters

`calendar`  

`type`  
Whether to fetch the actual locale (the locale from which the calendar data originates, with `Locale::ACTUAL_LOCALE`) or the valid locale, i.e., the most specific locale supported by ICU relatively to the requested locale – see `Locale::VALID_LOCALE`. From the most general to the most specific, the locales are ordered in this fashion – actual locale, valid locale, requested locale.

# Return Values

A locale string.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getLocale`

</div>

```
<?php
$cal = IntlCalendar::createInstance(IntlTimeZone::getGMT(), 'en_US_CALIFORNIA');
var_dump(
    $cal->getLocale(Locale::ACTUAL_LOCALE),
    $cal->getLocale(Locale::VALID_LOCALE)
);

    
```

    string(2) "en"
    string(5) "en_US"

        

</div>
