<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-prob-prime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_prob_prime

Check if number is "probably prime"

# Description

    int gmp_prob_prime(GMP $num, [int $repetitions = 10])

The function uses Miller-Rabin's probabilistic test to check if a number is a prime.

The sign of `num` is ignored: a negative number gives the same result as its absolute value.

# Parameters

`num`  
The number being checked as a prime.

`repetitions`  
Reasonable values of `repetitions` vary from 5 to 10 (default being 10); a higher value lowers the probability for a non-prime to pass as a "probable" prime.

# Return Values

If this function returns 0, `num` is definitely not prime. If it returns 1, then `num` is "probably" prime. If it returns 2, then `num` is surely prime.

# Examples

<div class="example">

<div class="title">

`gmp_prob_prime` example

</div>

```
<?php
// definitely not a prime
echo gmp_prob_prime("6") . "\n";

// probably a prime
echo gmp_prob_prime("1111111111111111111") . "\n";

// definitely a prime
echo gmp_prob_prime("11") . "\n";
?>

    
```

    0
    1
    2

        

</div>
