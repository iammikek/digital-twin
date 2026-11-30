<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/chunk-split.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

chunk_split

Split a string into smaller chunks

# Description

    string chunk_split(string $string, [int $length = 76], [string $separator = "\r\n"])

Can be used to split a string into smaller chunks which is useful for e.g. converting `base64_encode` output to match RFC 2045 semantics. It inserts `separator` every `length` characters.

# Parameters

`string`  
The string to be chunked.

`length`  
The chunk length.

`separator`  
The line ending sequence.

# Return Values

Returns the chunked string.

# Errors/Exceptions

Throws a ValueError if `length` is less than `1`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `length` is less than `1`. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`chunk_split` example

</div>

```
<?php
$data = 'This is quite a long string, which will get broken up because the line is going to be too long after base64 encoding it.';

// format $data using RFC 2045 semantics
$new_string = chunk_split(base64_encode($data));
echo $new_string, PHP_EOL;
?>

    
```

</div>

# See Also

`str_split`, `explode`, `wordwrap`, [RFC 2045](https://datatracker.ietf.org/doc/html/rfc2045)
