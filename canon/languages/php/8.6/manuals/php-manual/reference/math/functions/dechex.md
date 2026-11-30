<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/dechex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dechex

Decimal to hexadecimal

# Description

    string dechex(int $num)

Returns a string containing a hexadecimal representation of the given unsigned `num` argument.

The largest number that can be converted is `PHP_INT_MAX``* 2 + 1` (or `-1`): on 32-bit platforms, this will be `4294967295` in decimal, which results in `dechex` returning `ffffffff`.

# Parameters

`num`  
The decimal value to convert.

As PHP's `int` type is signed, but `dechex` deals with unsigned integers, negative integers will be treated as though they were unsigned.

# Return Values

Hexadecimal string representation of `num`.

# Examples

<div class="example">

<div class="title">

`dechex` example

</div>

```
<?php
echo dechex(10) . "\n";
echo dechex(47);
?>

    
```

    a
    2f

        

</div>

<div class="example">

<div class="title">

`dechex` example with large integers

</div>

```
<?php
// The output below assumes a 32-bit platform.
// Note that the output is the same for all values.
echo dechex(-1)."\n";
echo dechex(PHP_INT_MAX * 2 + 1)."\n";
echo dechex(pow(2, 32) - 1)."\n";
?>

    
```

    ffffffff
    ffffffff
    ffffffff

        

</div>

# See Also

`hexdec`, `decbin`, `decoct`, `base_convert`
