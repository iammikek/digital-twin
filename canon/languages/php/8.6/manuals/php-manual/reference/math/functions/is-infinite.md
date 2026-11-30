<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/is-infinite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_infinite

Checks whether a float is infinite

# Description

    bool is_infinite(float $num)

Returns whether the given `num` is either `INF` or -`INF`.

# Parameters

`num`  
The `float` to check

# Return Values

`true` if `num` is either `INF` or -`INF`, else `false`.

# Examples

<div class="example">

<div class="title">

`is_infinite` example

</div>

```
<?php
$inf = 1e308 * 2;

var_dump($inf, is_infinite($inf));

$negative_inf = -$inf;

var_dump($negative_inf, is_infinite($negative_inf));
?>

    
```

    float(INF)
    bool(true)
    float(-INF)
    bool(true)

        

</div>

# See Also

`is_finite`, `is_nan`
