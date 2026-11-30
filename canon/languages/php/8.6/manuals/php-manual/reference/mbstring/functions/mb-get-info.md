<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-get-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_get_info

Get internal settings of mbstring

# Description

    array mb_get_info([string $type = "all"])

`mb_get_info` returns the internal setting parameters of mbstring.

# Parameters

`type`  
If `type` is not specified or is specified as `"all"`, `"internal_encoding"`, `"http_input"`, `"http_output"`, `"http_output_conv_mimetypes"`, `"mail_charset"`, `"mail_header_encoding"`, `"mail_body_encoding"`, `"illegal_chars"`, `"encoding_translation"`, `"language"`, `"detect_order"`, `"substitute_character"` and `"strict_detection"` will be returned.

If `type` is specified as `"internal_encoding"`, `"http_input"`, `"http_output"`, `"http_output_conv_mimetypes"`, `"mail_charset"`, `"mail_header_encoding"`, `"mail_body_encoding"`, `"illegal_chars"`, `"encoding_translation"`, `"language"`, `"detect_order"`, `"substitute_character"` or `"strict_detection"` the specified setting parameter will be returned.

# Return Values

An `array` of type information if `type` is not specified, otherwise a specific `type`, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The `type`s `"func_overload"` and `"func_overload_list"` are no longer supported. |

# See Also

`mb_regex_encoding`, `mb_http_output`
