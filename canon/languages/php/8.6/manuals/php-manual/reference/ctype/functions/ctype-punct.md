<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-punct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_punct

Check for any printable character which is not whitespace or an alphanumeric character

# Description

    bool ctype_punct(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are punctuation character.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is printable, but neither letter, digit or blank, `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_punct` example

</div>

```
<?php
$strings = array('ABasdk!@!$#', '!@ # $', '*&$()');
foreach ($strings as $testcase) {
    if (ctype_punct($testcase)) {
        echo "The string $testcase consists of all punctuation.\n";
    } else {
        echo "The string $testcase does not consist of all punctuation.\n";
    }
}
?>

    
```

    The string ABasdk!@!$# does not consist of all punctuation.
    The string !@ # $ does not consist of all punctuation.
    The string *&$() consists of all punctuation.

        

</div>

# See Also

`ctype_cntrl`, `ctype_graph`, `IntlChar::ispunct`
