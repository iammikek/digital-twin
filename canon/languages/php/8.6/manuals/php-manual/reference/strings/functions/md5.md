<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/md5.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

md5

Calculate the md5 hash of a string

# Description

    string md5(string $string, [bool $binary = false])

Calculates the MD5 hash of `string` using the [RSA Data Security, Inc. MD5 Message-Digest Algorithm](https://datatracker.ietf.org/doc/html/rfc1321), and returns that hash.

# Parameters

`string`  
The string.

`binary`  
If the optional `binary` is set to `true`, then the md5 digest is instead returned in raw binary format with a length of 16.

# Return Values

Returns the hash as a 32-character hexadecimal number.

# Examples

<div class="example">

<div class="title">

A `md5` example

</div>

```
<?php
$str = 'apple';

if (md5($str) === '1f3870be274f6c49b3e31a0c6728957f') {
    echo "Would you like a green or red apple?";
}
?>

    
```

</div>

# See Also

`hash`, `password_hash`
