<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-internal-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_internal_encoding

Set/Get internal character encoding

# Description

    string mb_internal_encoding([string $encoding = null])

Set/Get the internal character encoding

# Parameters

`encoding`  
`encoding` is the character encoding name used for the HTTP input character encoding conversion, HTTP output character encoding conversion, and the default character encoding for string functions defined by the mbstring module. You should notice that the internal encoding is totally different from the one for multibyte regex.

# Return Values

If `encoding` is set, then In this case, the character encoding for multibyte regex is NOT changed. If `encoding` is omitted, then the current character encoding name is returned.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`mb_internal_encoding` example

</div>

```
<?php
/* Set internal character encoding to UTF-8 */
mb_internal_encoding("UTF-8");

/* Display current internal character encoding */
echo mb_internal_encoding();
?>

    
```

</div>

# See Also

`mb_http_input`, `mb_http_output`, `mb_detect_order`, `mb_regex_encoding`
