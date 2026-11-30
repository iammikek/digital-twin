<!-- Source: PHP Documentation, php/doc-en, reference/sodium/functions/sodium-base642bin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sodium_base642bin

Decodes a base64-encoded string into raw binary.

# Description

    string sodium_base642bin(string $string, int $id, [string $ignore = ""])

Converts a base64 encoded string into raw binary. Unlike `base64_decode`, `sodium_base642bin` is constant-time (a property that is important for any code that touches cryptographic inputs, such as plaintexts or keys) and supports multiple character sets.

# Parameters

`string`  
`string`; Encoded string.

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

`ignore`  
Characters to ignore when decoding (e.g. whitespace characters).

# Return Values

Decoded string.

# Examples

<div class="example">

<div class="title">

`sodium_base642bin` example

</div>

```
<?php
$string = 'VGhpcyBpcyBhbiBlbmNvZGVkIHN0cmluZw==';
echo sodium_base642bin($string, SODIUM_BASE64_VARIANT_ORIGINAL);
?>

   
```

    This is an encoded string

       

</div>

<div class="example">

<div class="title">

Example of the `id` parameter

</div>

```
<?php
var_dump(sodium_bin2hex(sodium_base642bin('rrZ5j+9OUYT/O1WWr3U0hw==', SODIUM_BASE64_VARIANT_ORIGINAL)));
var_dump(sodium_bin2hex(sodium_base642bin('rrZ5j+9OUYT/O1WWr3U0hw', SODIUM_BASE64_VARIANT_ORIGINAL_NO_PADDING)));
var_dump(sodium_bin2hex(sodium_base642bin('rrZ5j-9OUYT_O1WWr3U0hw==', SODIUM_BASE64_VARIANT_URLSAFE)));
var_dump(sodium_bin2hex(sodium_base642bin('rrZ5j-9OUYT_O1WWr3U0hw', SODIUM_BASE64_VARIANT_URLSAFE_NO_PADDING)));
?>

   
```

    string(32) "aeb6798fef4e5184ff3b5596af753487"
    string(32) "aeb6798fef4e5184ff3b5596af753487"
    string(32) "aeb6798fef4e5184ff3b5596af753487"
    string(32) "aeb6798fef4e5184ff3b5596af753487"

       

</div>

<div class="example">

<div class="title">

Example of the `ignore` parameter

</div>

```
<?php
$string = <<<'STR'
    VGhpcyBpcy
    BhbiBlbmNv
    ZGVkIHN0cm
    luZw==
STR;
var_dump(sodium_base642bin($string, SODIUM_BASE64_VARIANT_ORIGINAL, " \r\n"));
?>

   
```

    string(25) "This is an encoded string"

       

</div>

# See Also

base64_decode

sodium_bin2base64

sodium_bin2hex
