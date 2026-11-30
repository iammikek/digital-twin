<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-uniform.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_uniform

Probability density function of the uniform distribution

# Description

    float stats_dens_uniform(float $x, float $a, float $b)

Returns the probability density at `x`, where the random variable follows the uniform distribution of which the lower bound is `a` and the upper bound is `b`.

# Parameters

`x`  
The value at which the probability density is calculated

`a`  
The lower bound of the distribution

`b`  
The upper bound of the distribution

# Return Values

The probability density at `x` or `false` for failure.
