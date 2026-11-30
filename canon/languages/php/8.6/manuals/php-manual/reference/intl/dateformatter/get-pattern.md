<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter/get-pattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlDateFormatter::getPattern

datefmt_get_pattern

Get the pattern used for the IntlDateFormatter

# Description

    string IntlDateFormatter::getPattern()

    string datefmt_get_pattern(IntlDateFormatter $formatter)

Get pattern used by the formatter.

# Parameters

`formatter`  
The formatter resource.

# Return Values

The pattern string being used to format/parse, .

# Examples

<div class="example">

<div class="title">

`datefmt_get_pattern` example

</div>

```
<?php
$fmt = datefmt_create(
    'en_US',
    IntlDateFormatter::FULL,
    IntlDateFormatter::FULL,
    'America/Los_Angeles',
    IntlDateFormatter::GREGORIAN,
    'MM/dd/yyyy'
);
echo 'pattern of the formatter is : ' . datefmt_get_pattern($fmt);
echo 'First Formatted output with pattern is ' . datefmt_format($fmt, 0);
datefmt_set_pattern($fmt,'yyyymmdd hh:mm:ss z');
echo 'Now pattern of the formatter is : ' . datefmt_get_pattern($fmt);
echo 'Second Formatted output with pattern is ' . datefmt_format($fmt, 0);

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
    IntlDateFormatter::GREGORIAN,
    'MM/dd/yyyy'
);
echo 'pattern of the formatter is : ' . $fmt->getPattern();
echo 'First Formatted output is ' . $fmt->format(0);
$fmt->setPattern('yyyymmdd hh:mm:ss z');
echo 'Now pattern of the formatter is : ' . $fmt->getPattern();
echo 'Second Formatted output is ' . $fmt->format(0);
?>

    
```

</div>

    pattern of the formatter is : MM/dd/yyyy
    First Formatted output is 12/31/1969
    Now pattern of the formatter is : yyyymmdd hh:mm:ss z
    Second Formatted output is 19690031 04:00:00 PST

      

# See Also

`datefmt_set_pattern`, `datefmt_create`
