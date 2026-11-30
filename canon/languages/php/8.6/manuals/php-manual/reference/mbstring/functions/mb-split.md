<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-split.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_split

Split multibyte string using regular expression

# Description

    array mb_split(string $pattern, string $string, [int $limit = -1])

Split a multibyte `string` using regular expression `pattern` and returns the result as an `array`.

# Parameters

`pattern`  
The regular expression pattern.

`string`  
The `string` being split.

`limit`  
If optional parameter `limit` is specified, it will be split in `limit` elements as maximum.

# Return Values

The result as an `array`, .

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg`, `explode`
