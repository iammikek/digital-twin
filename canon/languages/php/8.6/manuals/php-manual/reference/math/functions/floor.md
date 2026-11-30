<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/floor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

floor

Round fractions down

# Description

    float floor(int $num)

Returns the next lowest integer value (as float) by rounding down `num` if necessary.

# Parameters

`num`  
The numeric value to round

# Return Values

`num` rounded to the next lowest integer. The return value of `floor` is still of type `float`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `num` no longer accepts internal objects which support numeric conversion. |

# Examples

<div class="example">

<div class="title">

`floor` example

</div>

```
<?php
echo floor(4.3), PHP_EOL;   // 4
echo floor(9.999), PHP_EOL; // 9
echo floor(-3.14), PHP_EOL; // -4
?>

    
```

</div>

# See Also

`ceil`, `round`
