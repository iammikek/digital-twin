<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-rot13.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_rot13

Perform the rot13 transform on a string

# Description

    string str_rot13(string $string)

Performs the ROT13 encoding on the `string` argument and returns the resulting string.

The ROT13 encoding simply shifts every letter by 13 places in the alphabet while leaving non-alpha characters untouched. Encoding and decoding are done by the same function, passing an encoded string as argument will return the original version.

# Parameters

`string`  
The input string.

# Return Values

Returns the ROT13 version of the given string.

# Examples

<div class="example">

<div class="title">

`str_rot13` example

</div>

```
<?php

echo str_rot13('PHP 4.3.0'); // CUC 4.3.0

?>

    
```

</div>
