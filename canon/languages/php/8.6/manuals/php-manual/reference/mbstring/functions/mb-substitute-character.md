<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-substitute-character.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_substitute_character

Set/Get substitution character

# Description

    string mb_substitute_character([string $substitute_character = null])

Specifies a substitution character when input character encoding is invalid or character code does not exist in output character encoding. Invalid characters may be substituted `"none"` (no output), `string` or `int` value (Unicode character code value).

This setting affects `mb_convert_encoding`, `mb_convert_variables`, `mb_convert_case`, `mb_strtolower`, `mb_strtoupper`, `mb_parse_str`, `mb_output_handler` and `mb_scrub`. Functions which return a part or a modified copy of a string, such as `mb_substr`, `mb_strstr`, `mb_strimwidth`, `mb_str_split`, `mb_trim`, `mb_convert_kana` or `mb_encode_numericentity`, may also use it for invalid characters in their result, depending on the PHP version and the encoding.

# Parameters

`substitute_character`  
Specify the Unicode value as an `int`, or as one of the following `string`s:

- `"none"`: no output

- `"long"`: Output character code value (Example: `U+3000`, `JIS+7E7E`)

- `"entity"`: Output character entity (Example: `&#x200;`)

# Return Values

If `substitute_character` is set, it returns `true` for success, otherwise returns `false`. If `substitute_character` is not set, it returns the current setting.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Passing an empty string to `substitute_character` is no longer supported; `"none"` should be passed instead. |

# Examples

<div class="example">

<div class="title">

`mb_substitute_character` example

</div>

```
<?php
/* Set with Unicode U+3013 (GETA MARK) */
mb_substitute_character(0x3013);

/* Set hex format */
mb_substitute_character("long");

/* Display current setting */
echo mb_substitute_character();
?>

    
```

</div>
