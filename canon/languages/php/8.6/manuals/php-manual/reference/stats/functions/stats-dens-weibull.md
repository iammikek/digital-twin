<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-weibull.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_weibull

Probability density function of the Weibull distribution

# Description

    float stats_dens_weibull(float $x, float $a, float $b)

Returns the probability density at `x`, where the random variable follows the Weibull distribution of which the shape parameter is `a` and the scale parameter is `b`.

# Parameters

`x`  
The value at which the probability density is calculated

`a`  
The shape parameter of the distribution

`b`  
The scale parameter of the distribution

# Return Values

The probability density at `x` or `false` for failure.
