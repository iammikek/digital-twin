<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strtoupper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strtoupper

Make a string uppercase

# Description

    string strtoupper(string $string)

Returns `string` with all ASCII alphabetic characters converted to uppercase.

Bytes in the range `"a"` (0x61) to `"z"` (0x7a) will be converted to the corresponding uppercase letter by subtracting 32 from each byte value.

This can be used to convert ASCII characters within strings encoded with UTF-8, since multibyte UTF-8 characters will be ignored. To convert multibyte non-ASCII characters, use `mb_strtoupper`.

# Parameters

`string`  
The input string.

# Return Values

Returns the uppercased string.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`strtoupper` example

</div>

```
<?php
$str = "Mary Had A Little Lamb and She LOVED It So";
$str = strtoupper($str);
echo $str; // Prints MARY HAD A LITTLE LAMB AND SHE LOVED IT SO
?>

    
```

</div>

# Notes

# See Also

`strtolower`, `ucfirst`, `ucwords`, `mb_strtoupper`
