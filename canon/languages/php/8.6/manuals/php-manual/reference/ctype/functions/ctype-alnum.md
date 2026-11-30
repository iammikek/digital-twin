<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-alnum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_alnum

Check for alphanumeric character(s)

# Description

    bool ctype_alnum(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are alphanumeric.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is either a letter or a digit, `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_alnum` example (using the default locale)

</div>

```
<?php
$strings = array('AbCd1zyZ9', 'foo!#$bar');
foreach ($strings as $testcase) {
    if (ctype_alnum($testcase)) {
        echo "The string $testcase consists of all letters or digits.\n";
    } else {
        echo "The string $testcase does not consist of all letters or digits.\n";
    }
}
?>

    
```

    The string AbCd1zyZ9 consists of all letters or digits.
    The string foo!#$bar does not consist of all letters or digits.

        

</div>

# See Also

`ctype_alpha`, `ctype_digit`, `setlocale`, `IntlChar::isalnum`
