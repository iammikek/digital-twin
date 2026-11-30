<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/sin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sin

Sine

# Description

    float sin(float $num)

`sin` returns the sine of the `num` parameter. The `num` parameter is in radians.

# Parameters

`num`  
A value in radians

# Return Values

The sine of `num`

# Examples

<div class="example">

<div class="title">

`sin` example

</div>

```
<?php
// Precision depends on your precision directive
echo sin(deg2rad(60)), PHP_EOL;  //  0.866025403 ...
echo sin(60), PHP_EOL;           // -0.304810621 ...
?>

    
```

</div>

# See Also

`asin`, `sinh`, `cos`, `tan`, `deg2rad`
