<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-neg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_neg

Negate number

# Description

    GMP gmp_neg(GMP $num)

Returns the negative value of a number.

# Parameters

`num`  

# Return Values

Returns -`num`, as a GMP number.

# Examples

<div class="example">

<div class="title">

`gmp_neg` example

</div>

```
<?php
$neg1 = gmp_neg("1");
echo gmp_strval($neg1) . "\n";
$neg2 = gmp_neg("-1");
echo gmp_strval($neg2) . "\n";
?>

    
```

    -1
    1

        

</div>
