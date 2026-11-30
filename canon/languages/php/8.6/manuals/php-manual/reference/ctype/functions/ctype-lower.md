<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-lower.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_lower

Check for lowercase character(s)

# Description

    bool ctype_lower(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are lowercase letters.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is a lowercase letter in the current locale.

# Examples

<div class="example">

<div class="title">

A `ctype_lower` example (using the default locale)

</div>

```
<?php
$strings = array('aac123', 'qiutoas', 'QASsdks');
foreach ($strings as $testcase) {
    if (ctype_lower($testcase)) {
        echo "The string $testcase consists of all lowercase letters.\n";
    } else {
        echo "The string $testcase does not consist of all lowercase letters.\n";
    }
}
?>

    
```

    The string aac123 does not consist of all lowercase letters.
    The string qiutoas consists of all lowercase letters.
    The string QASsdks does not consist of all lowercase letters.

        

</div>

# See Also

`ctype_alpha`, `ctype_upper`, `setlocale`, `IntlChar::islower`
