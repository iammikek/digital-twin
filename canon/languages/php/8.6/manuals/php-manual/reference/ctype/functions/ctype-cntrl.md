<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-cntrl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_cntrl

Check for control character(s)

# Description

    bool ctype_cntrl(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are control characters. Control characters are e.g. line feed, tab, escape.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is a control character from the current locale, `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_cntrl` example

</div>

```
<?php
$strings = array('string1' => "\n\r\t", 'string2' => 'arf12');
foreach ($strings as $name => $testcase) {
    if (ctype_cntrl($testcase)) {
        echo "The string '$name' consists of all control characters.\n";
    } else {
        echo "The string '$name' does not consist of all control characters.\n";
    }
}
?>

    
```

    The string 'string1' consists of all control characters.
    The string 'string2' does not consist of all control characters.

        

</div>

# See Also

`ctype_print`, `IntlChar::iscntrl`
