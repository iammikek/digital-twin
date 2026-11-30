<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/ob-get-length.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_get_length

Return the length of the output buffer

# Description

    int ob_get_length()

This will return the length of the contents in the output buffer, in bytes.

# Parameters

# Return Values

Returns the length of the output buffer contents, in bytes, or `false` if no buffering is active.

# Examples

<div class="example">

<div class="title">

A simple `ob_get_length` example

</div>

```
<?php

ob_start();

echo "Hello ";

$len1 = ob_get_length();

echo "World";

$len2 = ob_get_length();

ob_end_clean();

echo $len1 . ", " . $len2;
?>

    
```

    6, 11

        

</div>

# See Also

`ob_start`, `ob_get_contents`
