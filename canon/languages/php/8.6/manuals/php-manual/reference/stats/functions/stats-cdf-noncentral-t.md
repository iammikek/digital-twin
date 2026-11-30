<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-cdf-noncentral-t.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_cdf_noncentral_t

Calculates any one parameter of the non-central t-distribution give values for the others

# Description

    float stats_cdf_noncentral_t(float $par1, float $par2, float $par3, int $which)

Returns the cumulative distribution function, its inverse, or one of its parameters, of the non-central t-distribution. The kind of the return value and parameters (`par1`, `par2`, and `par3`) are determined by `which`.

The following table lists the return value and parameters by `which`. CDF, x, nu, and mu denotes cumulative distribution function, the value of the random variable, the degrees of freedom and the non-centrality parameter of the distribution, respectively.

| `which` | Return value | `par1` | `par2` | `par3` |
|---------|--------------|--------|--------|--------|
| 1       | CDF          | x      | nu     | mu     |
| 2       | x            | CDF    | nu     | mu     |
| 3       | nu           | x      | CDF    | mu     |
| 4       | mu           | x      | CDF    | nu     |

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

Returns CDF, x, nu, or mu, determined by `which`.
