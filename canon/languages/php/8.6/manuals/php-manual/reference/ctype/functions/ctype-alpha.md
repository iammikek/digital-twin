<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-alpha.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_alpha

Check for alphabetic character(s)

# Description

    bool ctype_alpha(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are alphabetic. In the standard `C` locale letters are just `[A-Za-z]` and `ctype_alpha` is equivalent to `(ctype_upper($text) || ctype_lower($text))` if \$text is just a single character, but other languages have letters that are considered neither upper nor lower case.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is a letter from the current locale, `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_alpha` example (using the default locale)

</div>

```
<?php
$strings = array('KjgWZC', 'arf12');
foreach ($strings as $testcase) {
    if (ctype_alpha($testcase)) {
        echo "The string $testcase consists of all letters.\n";
    } else {
        echo "The string $testcase does not consist of all letters.\n";
    }
}
?>

    
```

    The string KjgWZC consists of all letters.
    The string arf12 does not consist of all letters.

        

</div>

# See Also

`ctype_upper`, `ctype_lower`, `setlocale`, `IntlChar::isalpha`
