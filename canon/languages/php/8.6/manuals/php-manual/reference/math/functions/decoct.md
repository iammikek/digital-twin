<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/decoct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

decoct

Decimal to octal

# Description

    string decoct(int $num)

Returns a string containing an octal representation of the given `num` argument. The largest number that can be converted depends on the platform in use. For 32-bit platforms this is usually `4294967295` in decimal resulting in `37777777777`. For 64-bit platforms this is usually `9223372036854775807` in decimal resulting in `777777777777777777777`.

# Parameters

`num`  
Decimal value to convert

# Return Values

Octal string representation of `num`

# Examples

<div class="example">

<div class="title">

`decoct` example

</div>

```
<?php
echo decoct(15) . "\n";
echo decoct(264);
?>

    
```

    17
    410

        

</div>

# See Also

`octdec`, `decbin`, `dechex`, `base_convert`
