<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-clrbit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_clrbit

Clear bit

# Description

    void gmp_clrbit(GMP $num, int $index)

Clears (sets to 0) bit `index` in `num`. The index starts at 0.

# Parameters

`num`  
A `GMP` object.

`index`  
The index of the bit to clear. Index 0 represents the least significant bit.

# Return Values

# Errors/Exceptions

Throws a ValueError if `index` is negative or, as of PHP 8.5.0, too large.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_clrbit` example

</div>

```
<?php
$a = gmp_init("0xff");
gmp_clrbit($a, 0); // index starts at 0, least significant bit
echo gmp_strval($a) . "\n";
?>

   
```

    254

       

</div>

# Notes

> [!NOTE]
> Unlike most of the other GMP functions, `gmp_clrbit` must be called with a GMP object that already exists (using `gmp_init` for example). One will not be automatically created.

# See Also

`gmp_setbit`, `gmp_testbit`
