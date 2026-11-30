<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-cdf-binomial.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_cdf_binomial

Calculates any one parameter of the binomial distribution given values for the others

# Description

    float stats_cdf_binomial(float $par1, float $par2, float $par3, int $which)

Returns the cumulative distribution function, its inverse, or one of its parameters, of the binomial distribution. The kind of the return value and parameters (`par1`, `par2`, and `par3`) are determined by `which`.

The following table lists the return value and parameters by `which`. CDF, x, n, and p denotes cumulative distribution function, the number of successes, the number of trials, and the success rate for each trial, respectively.

| `which` | Return value | `par1` | `par2` | `par3` |
|---------|--------------|--------|--------|--------|
| 1       | CDF          | x      | n      | p      |
| 2       | x            | CDF    | n      | p      |
| 3       | n            | x      | CDF    | p      |
| 4       | p            | x      | CDF    | n      |

Return value and parameters

# Parameters

`par1`  
The first parameter

`par2`  
The second parameter

`par3`  
The third parameter

`which`  
The flag to determine what to be calculated

# Return Values

Returns CDF, x, n, or p, determined by `which`.
