<!-- Source: PHP Documentation, php/doc-en, reference/intl/grapheme/grapheme-strstr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

grapheme_strstr

Returns part of haystack string from the first occurrence of needle to the end of haystack

# Description

    string grapheme_strstr(string $haystack, string $needle, [bool $beforeNeedle = false], [string $locale = ""])

Returns part of haystack string from the first occurrence of needle to the end of haystack (including the needle).

# Parameters

`haystack`  
The input string. Must be valid UTF-8.

`needle`  
The string to look for. Must be valid UTF-8.

`beforeNeedle`  
If `true`, `grapheme_strstr` returns the part of the `haystack` before the first occurrence of the `needle` (excluding the `needle`).

`locale`  

# Return Values

Returns the portion of `haystack`, or `false` if `needle` is not found.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`grapheme_strstr` example

</div>

```
<?php

$char_a_ring_nfd = "a\xCC\x8A";  // 'LATIN SMALL LETTER A WITH RING ABOVE' (U+00E5) normalization form "D"
$char_o_diaeresis_nfd = "o\xCC\x88"; // 'LATIN SMALL LETTER O WITH DIAERESIS' (U+00F6) normalization form "D"

print urlencode(grapheme_strstr( $char_a_ring_nfd . $char_o_diaeresis_nfd . $char_a_ring_nfd, $char_o_diaeresis_nfd));

?>

   
```

</div>

    o%CC%88a%CC%8A

      

# See Also

`grapheme_stristr`, `grapheme_stripos`, `grapheme_strpos`, `grapheme_strripos`, `grapheme_strrpos`, [ Unicode Text Segmentation: Grapheme Cluster Boundaries ](https://unicode.org/reports/tr29/#Grapheme_Cluster_Boundaries)
