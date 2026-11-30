<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/deg2rad.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

deg2rad

Converts the number in degrees to the radian equivalent

# Description

    float deg2rad(float $num)

This function converts `num` from degrees to the radian equivalent.

# Parameters

`num`  
Angular value in degrees

# Return Values

The radian equivalent of `num`

# Examples

<div class="example">

<div class="title">

`deg2rad` example

</div>

```
<?php

echo deg2rad(45), PHP_EOL; // 0.785398163397
var_dump(deg2rad(45) === M_PI_4); // bool(true)

?>

    
```

</div>

# See Also

`rad2deg`
