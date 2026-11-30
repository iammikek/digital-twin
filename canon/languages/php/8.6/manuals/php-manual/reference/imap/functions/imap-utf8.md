<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-utf8.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_utf8

Converts MIME-encoded text to UTF-8

# Description

    string imap_utf8(string $mime_encoded_text)

Converts the given `mime_encoded_text` to UTF-8, if the declared charset is known to libc-client. Otherwise the given text is decoded, but not converted to UTF-8.

# Parameters

`mime_encoded_text`  
A MIME encoded string. MIME encoding method and the UTF-8 specification are described in [RFC2047](https://datatracker.ietf.org/doc/html/rfc2047) and [RFC2044](https://datatracker.ietf.org/doc/html/rfc2044) respectively.

# Return Values

Returns the decoded string, if possible converted to UTF-8.

# Examples

<div id="imap-utf8.example.basic" class="example">

<div class="title">

Basic `imap_utf8` Usage

</div>

```
<?php
echo imap_utf8("Johannes =?ISO-8859-1?Q?Schl=FCter?=");
?>

   
```

    Johannes Schlüter

       

</div>

# See Also

`imap_mime_header_decode`
