<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-xdigit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_xdigit

Check for character(s) representing a hexadecimal digit

# Description

    bool ctype_xdigit(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are hexadecimal 'digits'.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is a hexadecimal 'digit', that is a decimal digit or a character from `[A-Fa-f]` , `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_xdigit` example

</div>

```
<?php
$strings = array('AB10BC99', 'AR1012', 'ab12bc99');
foreach ($strings as $testcase) {
    if (ctype_xdigit($testcase)) {
        echo "The string $testcase consists of all hexadecimal digits.\n";
    } else {
        echo "The string $testcase does not consist of all hexadecimal digits.\n";
    }
}
?>

    
```

    The string AB10BC99 consists of all hexadecimal digits.
    The string AR1012 does not consist of all hexadecimal digits.
    The string ab12bc99 consists of all hexadecimal digits.

        

</div>

# See Also

`ctype_digit`, `IntlChar::isxdigit`
