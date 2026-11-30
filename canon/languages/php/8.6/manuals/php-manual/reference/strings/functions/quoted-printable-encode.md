<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/quoted-printable-encode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

quoted_printable_encode

Convert a 8 bit string to a quoted-printable string

# Description

    string quoted_printable_encode(string $string)

Returns a quoted printable string created according to [RFC2045](https://datatracker.ietf.org/doc/html/rfc2045), section 6.7.

This function is similar to `imap_8bit`, except this one does not require the IMAP module to work.

# Parameters

`string`  
The input string.

# Return Values

Returns the encoded string.

# Examples

<div class="example">

<div class="title">

`quoted_printable_encode` example

</div>

```
<?php

$encoded = quoted_printable_encode('Möchten Sie ein paar Äpfel?');

var_dump($encoded);
var_dump(quoted_printable_decode($encoded));
?>

    
```

    string(37) "M=C3=B6chten Sie ein paar =C3=84pfel?"
    string(29) "Möchten Sie ein paar Äpfel?"

        

</div>

# See Also

`quoted_printable_decode`, `iconv_mime_encode`
