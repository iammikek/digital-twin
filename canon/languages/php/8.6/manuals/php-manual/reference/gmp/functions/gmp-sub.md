<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-sub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_sub

Subtract numbers

# Description

    GMP gmp_sub(GMP $num1, GMP $num2)

Subtracts `num2` from `num1` and returns the result.

# Parameters

`num1`  
The number being subtracted from.

`num2`  
The number subtracted from `num1`.

# Return Values

# Examples

<div class="example">

<div class="title">

`gmp_sub` example

</div>

```
<?php
$sub = gmp_sub("281474976710656", "4294967296"); // 2^48 - 2^32
echo gmp_strval($sub) . "\n";
?>

    
```

    281470681743360

        

</div>
