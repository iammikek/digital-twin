<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-strimwidth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_strimwidth

Get truncated string with specified width

# Description

    string mb_strimwidth(string $string, int $start, int $width, [string $trim_marker = ""], [string $encoding = null])

Truncates `string` `string` to specified `width`, where halfwidth characters count as `1`, and fullwidth characters count as `2`. See <https://www.unicode.org/reports/tr11/> for details regarding East Asian character widths.

# Parameters

`string`  
The `string` being decoded.

`start`  
The start position offset. Number of characters from the beginning of string (first character is 0), or if start is negative, number of characters from the end of the string.

`width`  
The width of the desired trim. If negative width is specified, count from the end of the string.

> [!NOTE]
> Passing negative width is deprecated as of PHP 8.3.0.

`trim_marker`  
A string that is added to the end of string when string is truncated.

`encoding`  

# Return Values

The truncated `string`. If `trim_marker` is set, `trim_marker` replaces the last chars to match the `width`.

# Errors/Exceptions

# Changelog

| Version | Description                                                      |
|---------|------------------------------------------------------------------|
| 8.3.0   | Passing a negative `width` to `mb_strimwidth` is now deprecated. |
| 7.1.0   | Support for negative `start`s and `width`s has been added.       |

# Examples

<div class="example">

<div class="title">

`mb_strimwidth` example

</div>

```
<?php
echo mb_strimwidth("Hello World", 0, 10, "...");
// output: "Hello W..."
?>

    
```

</div>

# See Also

`mb_strwidth`, `mb_internal_encoding`
