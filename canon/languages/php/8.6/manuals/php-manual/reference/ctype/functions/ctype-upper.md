<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-upper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_upper

Check for uppercase character(s)

# Description

    bool ctype_upper(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are uppercase characters.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is an uppercase letter in the current locale.

# Examples

<div class="example">

<div class="title">

A `ctype_upper` example (using the default locale)

</div>

```
<?php
$strings = array('AKLWC139', 'LMNSDO', 'akwSKWsm');
foreach ($strings as $testcase) {
    if (ctype_upper($testcase)) {
        echo "The string $testcase consists of all uppercase letters.\n";
    } else {
        echo "The string $testcase does not consist of all uppercase letters.\n";
    }
}
?>

    
```

    The string AKLWC139 does not consist of all uppercase letters.
    The string LMNSDO consists of all uppercase letters.
    The string akwSKWsm does not consist of all uppercase letters.

        

</div>

# See Also

`ctype_alpha`, `ctype_lower`, `setlocale`, `IntlChar::isupper`
