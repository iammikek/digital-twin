<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-http-input.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_http_input

Detect HTTP input character encoding

# Description

    array mb_http_input([string $type = null])

Detects the HTTP input character encoding.

# Parameters

`type`  
Input string specifies the input type. `"G"` for GET, `"P"` for POST, `"C"` for COOKIE, `"S"` for string, `"L"` for list, and `"I"` for the whole list (will return `array`). If type is omitted, it returns the last input type processed.

# Return Values

The character encoding name, as per the `type`, or an array of character encoding names, if `type` is `"I"`. If `mb_http_input` does not process specified HTTP input, it returns `false`.

# Errors/Exceptions

Throws a ValueError if `type` is invalid.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `mb_http_input` now throws a ValueError if `type` is invalid. `type` is nullable now. |

# See Also

`mb_internal_encoding`, `mb_http_output`, `mb_detect_order`
