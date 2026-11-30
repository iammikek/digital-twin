<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strlen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strlen

Get string length

# Description

    int strlen(string $string)

Returns the length of the given `string`.

# Parameters

`string`  
The `string` being measured for length.

# Return Values

The length of the `string` in bytes.

# Examples

<div class="example">

<div class="title">

A `strlen` example

</div>

```
<?php
$str = 'abcdef';
echo strlen($str), PHP_EOL; // 6

$str = ' ab cd ';
echo strlen($str), PHP_EOL; // 7
?>

    
```

</div>

# Notes

> [!NOTE]
> `strlen` returns the number of bytes rather than the number of characters in a string.

# See Also

`count`, `grapheme_strlen`, `iconv_strlen`, `mb_strlen`
