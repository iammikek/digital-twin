<!-- Source: PHP Documentation, php/doc-en, reference/url/functions/base64-encode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

base64_encode

Encodes data with MIME base64

# Description

    string base64_encode(string $string)

Encodes the given `string` with base64.

This encoding is designed to make binary data survive transport through transport layers that are not 8-bit clean, such as mail bodies.

Base64-encoded data takes about 33% more space than the original data.

# Parameters

`string`  
The data to encode.

# Return Values

The encoded data, as a string.

# Examples

<div class="example">

<div class="title">

`base64_encode` example

</div>

```
<?php
$str = 'This is an encoded string';
echo base64_encode($str);
?>

    
```

    VGhpcyBpcyBhbiBlbmNvZGVkIHN0cmluZw==

        

</div>

# See Also

`base64_decode`, `sodium_bin2base64`, `chunk_split`, `convert_uuencode`, [RFC 2045](https://datatracker.ietf.org/doc/html/rfc2045) section 6.8
