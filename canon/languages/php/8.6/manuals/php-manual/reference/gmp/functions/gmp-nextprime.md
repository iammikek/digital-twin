<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-nextprime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_nextprime

Find next prime number

# Description

    GMP gmp_nextprime(GMP $num)

Find next prime number

# Parameters

`num`  

# Return Values

Return the next prime number greater than `num`, as a GMP number.

# Examples

<div class="example">

<div class="title">

`gmp_nextprime` example

</div>

```
<?php
$prime1 = gmp_nextprime(10); // next prime number greater than 10
$prime2 = gmp_nextprime(-1000); // next prime number greater than -1000

echo gmp_strval($prime1) . "\n";
echo gmp_strval($prime2) . "\n";
?>

    
```

    11
    2

        

</div>

# Notes

> [!NOTE]
> This function uses a probabilistic algorithm to identify primes and chances to get a composite number are extremely small.
