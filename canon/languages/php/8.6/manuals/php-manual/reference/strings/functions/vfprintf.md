<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/vfprintf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

vfprintf

Write a formatted string to a stream

# Description

    int vfprintf(resource $stream, string $format, array $values)

Write a string produced according to `format` to the stream resource specified by `stream`.

Operates as `fprintf` but accepts an array of arguments, rather than a variable number of arguments.

# Parameters

`stream`  

`values`  

# Return Values

Returns the length of the outputted string.

# Errors/Exceptions

# Changelog

# Examples

<div class="example">

<div class="title">

`vfprintf`: zero-padded integers

</div>

```
<?php
if (!($fp = fopen('date.txt', 'w')))
    return;

$year = 2025;
$month = 5;
$day = 6;
vfprintf($fp, "%04d-%02d-%02d", array($year, $month, $day));
// will write the formatted ISO date to date.txt
?>

    
```

</div>

# See Also

`printf`, `sprintf`, `fprintf`, `vprintf`, `vsprintf`, `sscanf`, `fscanf`, `number_format`, `date`
