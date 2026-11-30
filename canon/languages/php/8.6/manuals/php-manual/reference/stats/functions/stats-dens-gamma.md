<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-gamma.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_gamma

Probability density function of the gamma distribution

# Description

    float stats_dens_gamma(float $x, float $shape, float $scale)

Returns the probability density at `x`, where the random variable follows the gamma distribution of which the shape parameter is `shape` and the scale parameter is `scale`.

# Parameters

`x`  
The value at which the probability density is calculated

`shape`  
The shape parameter of the distribution

`scale`  
The scale parameter of the distribution

# Return Values

The probability density at `x` or `false` for failure.
