<!-- Source: PHP Documentation, php/doc-en, reference/intl/intldatepatterngenerator/getbestpattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDatePatternGenerator::getBestPattern

Determines the most suitable date/time format

# Description

    string IntlDatePatternGenerator::getBestPattern(string $skeleton)

Determines which date/time format is most suitable for a particular locale.

# Parameters

`skeleton`  
The skeleton.

# Return Values

Returns an ICU date/time pattern accepted by `IntlDateFormatter` on success, .

# Examples

<div class="example">

<div class="title">

IntlDatePatternGenerator::getBestPattern example

</div>

```
<?php

$skeleton = 'YYYYMMdd';
$today = \DateTimeImmutable::createFromFormat('Y-m-d', '2021-04-24');
 
$patternGenerator = new \IntlDatePatternGenerator('de_DE');
$pattern = $patternGenerator->getBestPattern($skeleton);
echo 'de: ', \IntlDateFormatter::formatObject($today, $pattern, 'de_DE'), "\n";
 
$patternGenerator = new \IntlDatePatternGenerator('en_US');
$pattern = $patternGenerator->getBestPattern($skeleton);
echo 'en: ', \IntlDateFormatter::formatObject($today, $pattern, 'en_US');
?>

    
```

    de: 24.04.2021
    en: 04/24/2021

        

</div>
