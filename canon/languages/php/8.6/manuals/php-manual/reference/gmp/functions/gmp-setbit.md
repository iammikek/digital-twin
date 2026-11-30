<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-setbit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_setbit

Set bit

# Description

    void gmp_setbit(GMP $num, int $index, [bool $value = true])

Sets bit `index` in `num`.

# Parameters

`num`  
A `GMP` object.

`index`  
The index of the bit to set. Index 0 represents the least significant bit.

`value`  
True to set the bit (set it to 1/on); false to clear the bit (set it to 0/off).

# Return Values

# Errors/Exceptions

Throws a ValueError if `index` is negative or too large.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_setbit` example - 0 index

</div>

```
<?php
$a = gmp_init("2"); //
echo gmp_strval($a), ' -> 0b', gmp_strval($a, 2), "\n";
gmp_setbit($a, 0); // 0b10 now becomes 0b11
echo gmp_strval($a), ' -> 0b', gmp_strval($a, 2), "\n";
?>

    
```

    2 -> 0b10
    3 -> 0b11

        

</div>

<div class="example">

<div class="title">

`gmp_setbit` example - 1 index

</div>

```
<?php
$a = gmp_init("0xfd");
echo gmp_strval($a), ' -> 0b', gmp_strval($a, 2), "\n";
gmp_setbit($a, 1); // index starts at 0
echo gmp_strval($a), ' -> 0b', gmp_strval($a, 2), "\n";
?>

    
```

    253 -> 0b11111101
    255 -> 0b11111111

        

</div>

<div class="example">

<div class="title">

`gmp_setbit` example - clearing a bit

</div>

```
<?php
$a = gmp_init("0xff");
echo gmp_strval($a), ' -> 0b', gmp_strval($a, 2), "\n";
gmp_setbit($a, 0, false); // clear bit at index 0
echo gmp_strval($a), ' -> 0b', gmp_strval($a, 2), "\n";
?>

    
```

    255 -> 0b11111111
    254 -> 0b11111110

        

</div>

# Notes

> [!NOTE]
> Unlike most of the other GMP functions, `gmp_setbit` must be called with a GMP object that already exists (using `gmp_init` for example). One will not be automatically created.

# See Also

`gmp_clrbit`, `gmp_testbit`
