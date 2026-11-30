<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlcalendar/getkeywordvaluesforlocale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlCalendar::getKeywordValuesForLocale

Get set of locale keyword values

# Description

    IntlIterator IntlCalendar::getKeywordValuesForLocale(string $keyword, string $locale, bool $onlyCommon)

    IntlIterator intlcal_get_keyword_values_for_locale(string $keyword, string $locale, bool $onlyCommon)

For a given locale key, get the set of values for that key that would result in a different behavior. For now, only the `'calendar'` keyword is supported.

This function requires ICU 4.2 or later.

# Parameters

`keyword`  
The locale keyword for which relevant values are to be queried. Only `'calendar'` is supported.

`locale`  
The locale onto which the keyword/value pair are to be appended.

`onlyCommon`  
Whether to show only the values commonly used for the specified locale.

# Return Values

An iterator that yields strings with the locale keyword values.

# Examples

<div class="example">

<div class="title">

`IntlCalendar::getKeywordValuesForLocale`

</div>

```
<?php
print_r(
        iterator_to_array(
                IntlCalendar::getKeywordValuesForLocale(
                        'calendar', 'fa_IR', true)));
print_r(
        iterator_to_array(
                IntlCalendar::getKeywordValuesForLocale(
                        'calendar', 'fa_IR', false)));





    
```

    Array
    (
        [0] => persian
        [1] => gregorian
        [2] => islamic
        [3] => islamic-civil
    )
    Array
    (
        [0] => persian
        [1] => gregorian
        [2] => islamic
        [3] => islamic-civil
        [4] => japanese
        [5] => buddhist
        [6] => roc
        [7] => hebrew
        [8] => chinese
        [9] => indian
        [10] => coptic
        [11] => ethiopic
        [12] => ethiopic-amete-alem
    )


        

</div>
