<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-parse-str.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_parse_str

Parse GET/POST/COOKIE data and set global variable

# Description

    bool mb_parse_str(string $string, array $result)

Parses GET/POST/COOKIE data and sets global variables. Since PHP does not provide raw POST/COOKIE data, it can only be used for GET data for now. It parses URL encoded data, detects encoding, converts coding to internal encoding and set values to the `result` `array` or global variables.

# Parameters

`string`  
The URL encoded data.

`result`  
An `array` containing decoded and character encoded converted values.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The second parameter was no longer optional. |
| 7.2.0 | Calling `mb_parse_str` without the second parameter was deprecated. |

# See Also

`mb_detect_order`, `mb_internal_encoding`
