<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-testbit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_testbit

Tests if a bit is set

# Description

    bool gmp_testbit(GMP $num, int $index)

Tests if the specified bit is set.

# Parameters

`num`  

`index`  
The bit to test

# Return Values

Returns `true` if the bit is set in `num`, otherwise `false`.

# Errors/Exceptions

Throws a ValueError if `index` is negative or, as of PHP 8.5.0, too large.

Prior to PHP 8.0.0, an `E_WARNING` was raised and `false` was returned instead.

# Examples

<div class="example">

<div class="title">

`gmp_testbit` example

</div>

```
<?php
$n = gmp_init("1000000");
var_dump(gmp_testbit($n, 1));
gmp_setbit($n, 1);
var_dump(gmp_testbit($n, 1));
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

`gmp_setbit`, `gmp_clrbit`
