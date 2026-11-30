<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-bin2base64.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_bin2base64

Encodes a raw binary string with base64.

# Description

    string sodium_bin2base64(string $string, int $id)

Converts a raw binary string into a base64-encoded string. Unlike `base64_encode`, `sodium_bin2base64` is constant-time (a property that is important for any code that touches cryptographic inputs, such as plaintexts or keys) and supports multiple character sets.

# Parameters

`string`  
Raw binary string.

`id`  
SODIUM_BASE64_VARIANT_ORIGINAL

for standard (

A-Za-z0-9/\\

) Base64 encoding.

SODIUM_BASE64_VARIANT_ORIGINAL_NO_PADDING

for standard (

A-Za-z0-9/\\

) Base64 encoding, without

=

padding characters.

SODIUM_BASE64_VARIANT_URLSAFE

for URL-safe (

A-Za-z0-9\\\_

) Base64 encoding.

SODIUM_BASE64_VARIANT_URLSAFE_NO_PADDING

for URL-safe (

A-Za-z0-9\\\_

) Base64 encoding, without

=

padding characters.

# Return Values

Base64-encoded string.

# Examples

<div class="example">

<div class="title">

`sodium_bin2base64` example

</div>

```
<?php
$string = 'This is an encoded string';
echo sodium_bin2base64($string, SODIUM_BASE64_VARIANT_ORIGINAL);
?>

   
```

    VGhpcyBpcyBhbiBlbmNvZGVkIHN0cmluZw==

       

</div>

<div class="example">

<div class="title">

Example of the `id` parameter

</div>

```
<?php
$binaryString = sodium_hex2bin('aeb6798fef4e5184ff3b5596af753487');
var_dump(sodium_bin2base64($binaryString, SODIUM_BASE64_VARIANT_ORIGINAL));
var_dump(sodium_bin2base64($binaryString, SODIUM_BASE64_VARIANT_ORIGINAL_NO_PADDING));
var_dump(sodium_bin2base64($binaryString, SODIUM_BASE64_VARIANT_URLSAFE));
var_dump(sodium_bin2base64($binaryString, SODIUM_BASE64_VARIANT_URLSAFE_NO_PADDING));
?>

   
```

    string(24) "rrZ5j+9OUYT/O1WWr3U0hw=="
    string(22) "rrZ5j+9OUYT/O1WWr3U0hw"
    string(24) "rrZ5j-9OUYT_O1WWr3U0hw=="
    string(22) "rrZ5j-9OUYT_O1WWr3U0hw"

       

</div>

# See Also

base64_encode

sodium_base642bin

sodium_hex2bin
