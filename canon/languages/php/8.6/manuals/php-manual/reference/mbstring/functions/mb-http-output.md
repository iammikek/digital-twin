<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-http-output.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_http_output

Set/Get HTTP output character encoding

# Description

    string mb_http_output([string $encoding = null])

Set/Get the HTTP output character encoding. Output after this function is called will be converted from the set internal encoding to `encoding`.

# Parameters

`encoding`  
If `encoding` is set, `mb_http_output` sets the HTTP output character encoding to `encoding`.

If `encoding` is omitted, `mb_http_output` returns the current HTTP output character encoding.

# Return Values

If `encoding` is omitted, `mb_http_output` returns the current HTTP output character encoding. Otherwise,

# Errors/Exceptions

Throws a ValueError if `encoding` contains null bytes.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `mb_http_output` now throws a ValueError if `encoding` contains null bytes. |

# See Also

`mb_internal_encoding`, `mb_http_input`, `mb_detect_order`
