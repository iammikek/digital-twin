<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-getcsv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_getcsv

Parse a CSV string into an array

# Description

    array str_getcsv(string $string, [string $separator = ","], [string $enclosure = "\""], [string $escape = "\\"])

Parses a string input for fields in CSV format and returns an array containing the fields read.

# Parameters

`string`  
The string to parse.

# Return Values

Returns an indexed array containing the fields read.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now throws a ValueError if `separator`, `enclosure`, or `escape` is invalid. This mimics the behavior of `fgetcsv` and `fputcsv`. |
| 7.4.0 | The `escape` parameter now interprets an empty string as signal to disable the proprietary escape mechanism. Formerly, an empty string was treated like the default parameter value. |

# Examples

<div class="example">

<div class="title">

`str_getcsv` example

</div>

```
<?php

$string = 'PHP,Java,Python,Kotlin,Swift';
$data = str_getcsv($string, escape: '\\');

var_dump($data);
?>

    
```

    array(5) {
      [0]=>
      string(3) "PHP"
      [1]=>
      string(4) "Java"
      [2]=>
      string(6) "Python"
      [3]=>
      string(6) "Kotlin"
      [4]=>
      string(5) "Swift"
    }

        

</div>

<div class="example">

<div class="title">

`str_getcsv` example with an empty string

</div>

> [!CAUTION]
> On an empty string this function returns the value `[null]` instead of an empty array.

```
<?php

$string = '';
$data = str_getcsv($string, escape: '\\');

var_dump($data);
?>

    
```

    array(1) {
      [0]=>
      NULL
    }

        

</div>

# See Also

fputcsv

fgetcsv

SplFileObject::fgetcsv

SplFileObject::fputcsv

SplFileObject::setCsvControl

SplFileObject::getCsvControl
