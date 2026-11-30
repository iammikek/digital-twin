<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/convert-uuencode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

convert_uuencode

Uuencode a string

# Description

    string convert_uuencode(string $string)

`convert_uuencode` encodes a string using the uuencode algorithm.

Uuencode translates all strings (including binary data) into printable characters, making them safe for network transmissions. Uuencoded data is about 35% larger than the original.

> [!NOTE]
> `convert_uuencode` neither produces the `begin` nor the `end` line, which are part of uuencoded *files*.

# Parameters

`string`  
The data to be encoded.

# Return Values

Returns the uuencoded data.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Prior to this version, trying to convert an empty string returned `false` for no particular reason. |

# Examples

<div class="example">

<div class="title">

`convert_uuencode` example

</div>

```
<?php
$some_string = "test\ntext text\r\n";

echo convert_uuencode($some_string);
?>

    
```

    0=&5S=`IT97AT('1E>'0-"@``
    `

        

</div>

# See Also

`convert_uudecode`, `base64_encode`
