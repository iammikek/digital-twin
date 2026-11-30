<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/octdec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

octdec

Octal to decimal

# Description

    int octdec(string $octal_string)

Returns the decimal equivalent of the octal number represented by the `octal_string` argument.

# Parameters

`octal_string`  
The octal string to convert. Any invalid characters in `octal_string` are silently ignored. As of PHP 7.4.0 supplying any invalid characters is deprecated.

# Return Values

The decimal representation of `octal_string`

# Changelog

| Version | Description |
|----|----|
| 7.4.0 | Passing invalid characters will now generate a deprecation notice. The result will still be computed as if the invalid characters did not exist. |

# Examples

<div class="example">

<div class="title">

`octdec` example

</div>

```
<?php
echo octdec('77') . "\n";
echo octdec(decoct(45));
?>

    
```

    63
    45

        

</div>

# Notes

> [!NOTE]
> The function can convert numbers that are too large to fit into the platforms `int` type, larger values are returned as `float` in that case.

# See Also

`decoct`, `bindec`, `hexdec`, `base_convert`
