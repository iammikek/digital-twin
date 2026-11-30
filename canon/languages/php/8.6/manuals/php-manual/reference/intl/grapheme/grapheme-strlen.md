<!-- Source: PHP Documentation, php/doc-en, reference/intl/grapheme/grapheme-strlen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

grapheme_strlen

Get string length in grapheme units

# Description

    int grapheme_strlen(string $string)

Get string length in grapheme units (not bytes or characters)

# Parameters

`string`  
The string being measured for length. It must be a valid UTF-8 string.

# Return Values

The length of the string on success, `null` or `false` on failure.

# Examples

<div class="example">

<div class="title">

`grapheme_strlen` example

</div>

```
<?php

$char_a_ring_nfd = "a\xCC\x8A";  // 'LATIN SMALL LETTER A WITH RING ABOVE' (U+00E5) normalization form "D"
$char_o_diaeresis_nfd = "o\xCC\x88"; // 'LATIN SMALL LETTER O WITH DIAERESIS' (U+00F6) normalization form "D"

print grapheme_strlen( 'abc' . $char_a_ring_nfd . $char_o_diaeresis_nfd . $char_a_ring_nfd);

?>

   
```

</div>

    6

      

<div class="example">

<div class="title">

Handling invalid UTF-8 input

</div>

`grapheme_strlen` returns `null` or `false` on failure, including when the input is not valid UTF-8. Use `intl_get_error_code` and `intl_error_name` to retrieve the ICU error details.

```
<?php

$string = "\xFF"; // invalid UTF-8 byte sequence
$length = grapheme_strlen($string);

if (!is_int($length)) {
    $code = intl_get_error_code();
    printf("grapheme_strlen() failed: %s (%d)\n", intl_error_name($code), $code);
} else {
    echo $length, PHP_EOL;
}

?>

   
```

    grapheme_strlen() failed: U_INVALID_CHAR_FOUND (10)

       

</div>

# See Also

[ Unicode Text Segmentation: Grapheme Cluster Boundaries ](https://unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries), `iconv_strlen`, `mb_strlen`, `strlen`, `intl_get_error_code`, `intl_error_name`
