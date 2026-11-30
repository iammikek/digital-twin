<!-- Source: PHP Documentation, php/doc-en, reference/ctype/functions/ctype-graph.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ctype_graph

Check for any printable character(s) except space

# Description

    bool ctype_graph(mixed $text)

Checks if all of the characters in the provided `string`, `text`, creates visible output.

# Parameters

`text`  
The tested string.

# Return Values

Returns `true` if every character in `text` is printable and actually creates visible output (no white space), `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `ctype_graph` example

</div>

```
<?php
$strings = array('string1' => "asdf\n\r\t", 'string2' => 'arf12', 'string3' => 'LKA#@%.54');
foreach ($strings as $name => $testcase) {
    if (ctype_graph($testcase)) {
        echo "The string '$name' consists of all (visibly) printable characters.\n";
    } else {
        echo "The string '$name' does not consist of all (visibly) printable characters.\n";
    }
}
?>

    
```

    The string 'string1' does not consist of all (visibly) printable characters.
    The string 'string2' consists of all (visibly) printable characters.
    The string 'string3' consists of all (visibly) printable characters.

        

</div>

# See Also

`ctype_alnum`, `ctype_print`, `ctype_punct`, `IntlChar::isgraph`
