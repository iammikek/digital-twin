<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-regex-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_regex_encoding

Set/Get character encoding for multibyte regex

# Description

    string mb_regex_encoding([string $encoding = null])

Set/Get character encoding for a multibyte regex.

# Parameters

`encoding`  

# Return Values

If `encoding` is set, then In this case, the internal character encoding is NOT changed. If `encoding` is omitted, then the current character encoding name for a multibyte regex is returned.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`mb_internal_encoding`, `mb_ereg`
