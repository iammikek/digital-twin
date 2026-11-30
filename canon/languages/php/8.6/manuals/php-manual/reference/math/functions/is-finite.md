<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/is-finite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_finite

Checks whether a float is finite

# Description

    bool is_finite(float $num)

Returns whether the given `num` is a finite float.

A finite float is neither `NAN` (`is_nan`), nor infinite (`is_infinite`).

# Parameters

`num`  
The `float` to check

# Return Values

`true` if `num` is none of `NAN`, `INF`, -`INF`, else `false`.

# Examples

<div class="example">

<div class="title">

`is_finite` example

</div>

```
<?php
$float = 1.2345;
var_dump($float, is_finite($float));

$nan = sqrt(-1);
var_dump($nan, is_finite($nan));

$inf = 1e308 * 2;
var_dump($inf, is_finite($inf));
?>

    
```

    float(1.2345)
    bool(true)
    float(NAN)
    bool(false)
    float(INF)
    bool(false)

        

</div>

# See Also

`is_infinite`, `is_nan`
