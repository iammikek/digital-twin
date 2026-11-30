<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/hex2bin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

hex2bin

Decodes a hexadecimally encoded binary string

# Description

    string hex2bin(string $string)

Decodes a hexadecimally encoded binary string.

> [!CAUTION]
> This function does *NOT* convert a hexadecimal number to a binary number. This can be done using the `base_convert` function.

# Parameters

`string`  
Hexadecimal representation of data.

# Return Values

Returns the binary representation of the given data .

# Errors/Exceptions

If the hexadecimal input string is of odd length or invalid hexadecimal string an `E_WARNING` level error is thrown.

# Examples

<div id="hex2bin.example.basic" class="example">

<div class="title">

`hex2bin` example

</div>

```
<?php
$hex = hex2bin("6578616d706c65206865782064617461");
var_dump($hex);
?>

   
```

    string(16) "example hex data"

       

</div>

# See Also

`bin2hex`, `unpack`
