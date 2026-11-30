<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/bin2hex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bin2hex

Convert binary data into hexadecimal representation

# Description

    string bin2hex(string $string)

Returns an ASCII string containing the hexadecimal representation of `string`. The conversion is done byte-wise with the high-nibble first.

# Parameters

`string`  
A string.

# Return Values

Returns the hexadecimal representation of the given string.

# Examples

<div class="example">

<div class="title">

`bin2hex` example

</div>

```
<?php

$hex = bin2hex('Hello world!');

var_dump($hex);
var_dump(hex2bin($hex));
?>

    
```

    string(24) "48656c6c6f20776f726c6421"
    string(12) "Hello world!"

        

</div>

# See Also

`hex2bin`, `pack`
