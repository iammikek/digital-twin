<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_import

Import from a binary string

# Description

    GMP gmp_import(string $data, [int $word_size = 1], [int $flags = GMP_MSW_FIRST | GMP_NATIVE_ENDIAN])

Import a GMP number from a binary string

# Parameters

`data`  
The binary string being imported

`word_size`  
Default value is 1. The number of bytes in each chunk of binary data. This is mainly used in conjunction with the options parameter.

`flags`  
Default value is `GMP_MSW_FIRST` \| `GMP_NATIVE_ENDIAN`.

# Return Values

Returns a GMP number.

# Changelog

| Version | Description                                         |
|---------|-----------------------------------------------------|
| 8.0.0   | This function no longer returns `false` on failure. |

# Examples

<div class="example">

<div class="title">

`gmp_import` example

</div>

```
<?php
$number = gmp_import("\0");
echo gmp_strval($number) . "\n";

$number = gmp_import("\0\1\2");
echo gmp_strval($number) . "\n";
?>

    
```

    0
    258

        

</div>

# See Also

`gmp_export`
