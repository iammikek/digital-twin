<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/sha1-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sha1_file

Calculate the sha1 hash of a file

# Description

    string sha1_file(string $filename, [bool $binary = false])

Calculates the sha1 hash of the file specified by `filename` using the [US Secure Hash Algorithm 1](https://datatracker.ietf.org/doc/html/rfc3174), and returns that hash. The hash is a 40-character hexadecimal number.

# Parameters

`filename`  
The filename of the file to hash.

`binary`  
When `true`, returns the digest in raw binary format with a length of 20.

# Return Values

Returns a string on success, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`sha1_file` example

</div>

```
<?php
foreach (glob('/examples/*.xml') as $ent)
{
    if (is_dir($ent)) {
        continue;
    }

    echo $ent . ' (SHA1: ' . sha1_file($ent) . ')', PHP_EOL;
}
?>

    
```

</div>

# See Also

`hash_file`, `hash_init`, `sha1`
