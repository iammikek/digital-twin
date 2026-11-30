<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-print.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_print

Check for printable character(s)

# Description

    bool ctype_print(mixed $text)

Checks if all of the characters in the provided `string`, `text`, are printable.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` will actually create output (including blanks). Returns `false` if `text` contains control characters or characters that do not have any output or control function at all.

# Examples

<div class="example">

<div class="title">

A `ctype_print` example

</div>

```
<?php
$strings = array('string1' => "asdf\n\r\t", 'string2' => 'arf12', 'string3' => 'LKA#@%.54');
foreach ($strings as $name => $testcase) {
    if (ctype_print($testcase)) {
        echo "The string '$name' consists of all printable characters.\n";
    } else {
        echo "The string '$name' does not consist of all printable characters.\n";
    }
}
?>

    
```

    The string 'string1' does not consist of all printable characters.
    The string 'string2' consists of all printable characters.
    The string 'string3' consists of all printable characters.

        

</div>

# See Also

`ctype_cntrl`, `ctype_graph`, `ctype_punct`, `IntlChar::isprint`
