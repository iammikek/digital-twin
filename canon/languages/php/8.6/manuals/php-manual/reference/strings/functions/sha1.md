<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/sha1.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sha1

Calculate the sha1 hash of a string

# Description

    string sha1(string $string, [bool $binary = false])

Calculates the sha1 hash of `string` using the [US Secure Hash Algorithm 1](https://datatracker.ietf.org/doc/html/rfc3174).

# Parameters

`string`  
The input string.

`binary`  
If the optional `binary` is set to `true`, then the sha1 digest is instead returned in raw binary format with a length of 20, otherwise the returned value is a 40-character hexadecimal number.

# Return Values

Returns the sha1 hash as a string.

# Examples

<div class="example">

<div class="title">

A `sha1` example

</div>

```
<?php
$str = 'apple';

if (sha1($str) === 'd0be2dc421be4fcd0172e5afceea3970e2f3d940') {
    echo "Would you like a green or red apple?";
}
?>

    
```

</div>

# See Also

`hash`, `password_hash`
