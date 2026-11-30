<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/md5-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

md5_file

Calculates the md5 hash of a given file

# Description

    string md5_file(string $filename, [bool $binary = false])

Calculates the MD5 hash of the file specified by the `filename` parameter using the [RSA Data Security, Inc. MD5 Message-Digest Algorithm](https://datatracker.ietf.org/doc/html/rfc1321), and returns that hash. The hash is a 32-character hexadecimal number.

# Parameters

`filename`  
The filename

`binary`  
When `true`, returns the digest in raw binary format with a length of 16.

# Return Values

Returns a string on success, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Usage example of `md5_file`

</div>

```
<?php
$file = '/examples/book.xml';

echo 'MD5 file hash of ' . $file . ': ' . md5_file($file);
?>

    
```

</div>

# See Also

`hash_file`, `hash_init`, `md5`
