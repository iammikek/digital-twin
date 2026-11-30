<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-cauchy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_cauchy

Probability density function of the Cauchy distribution

# Description

    float stats_dens_cauchy(float $x, float $ave, float $stdev)

Returns the probability density at `x`, where the random variable follows the Cauchy distribution whose location and scale are `ave` and `stdev`, respectively.

# Parameters

`x`  
The value at which the probability density is calculated

`ave`  
The location parameter of the distribution

`stdev`  
The scale parameter of the distribution

# Return Values

The probability density at `x` or `false` for failure.
