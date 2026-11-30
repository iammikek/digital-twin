<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-digit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_digit

Check for numeric character(s)

# Description

    bool ctype_digit(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are numerical.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in the string `text` is a decimal digit, `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_digit` example

</div>

```
<?php
$strings = array('1820.20', '10002', 'wsl!12');
foreach ($strings as $testcase) {
    if (ctype_digit($testcase)) {
        echo "The string $testcase consists of all digits.\n";
    } else {
        echo "The string $testcase does not consist of all digits.\n";
    }
}
?>

    
```

    The string 1820.20 does not consist of all digits.
    The string 10002 consists of all digits.
    The string wsl!12 does not consist of all digits.

        

</div>

<div class="example">

<div class="title">

A `ctype_digit` example comparing strings with integers

</div>

```
<?php

$numeric_string = '42';
$integer        = 42;

ctype_digit($numeric_string);  // true
ctype_digit($integer);         // false (ASCII 42 is the * character)

is_numeric($numeric_string);   // true
is_numeric($integer);          // true
?>

    
```

</div>

# See Also

`ctype_alnum`, `ctype_xdigit`, `is_numeric`, `is_int`, `is_string`, `IntlChar::isdigit`
