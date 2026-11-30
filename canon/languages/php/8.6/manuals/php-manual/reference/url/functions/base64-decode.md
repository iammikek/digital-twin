<!-- Source: PHP Documentation, php/doc-en, reference/url/functions/base64-decode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

base64_decode

Decodes data encoded with MIME base64

# Description

    string base64_decode(string $string, [bool $strict = false])

Decodes a base64 encoded `string`.

# Parameters

`string`  
The encoded data.

`strict`  
If the `strict` parameter is set to `true` then the `base64_decode` function will return `false` if the input contains character from outside the base64 alphabet. Otherwise invalid characters will be silently discarded.

# Return Values

Returns the decoded data. The returned data may be binary.

# Examples

<div class="example">

<div class="title">

`base64_decode` example

</div>

```
<?php
$str = 'VGhpcyBpcyBhbiBlbmNvZGVkIHN0cmluZw==';
echo base64_decode($str);
?>

    
```

    This is an encoded string

        

</div>

# See Also

`base64_encode`, `sodium_base642bin`, [RFC 2045](https://datatracker.ietf.org/doc/html/rfc2045) section 6.8
