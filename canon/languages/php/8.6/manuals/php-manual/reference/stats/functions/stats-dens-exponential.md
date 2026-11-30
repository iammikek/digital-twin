<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-exponential.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_exponential

Probability density function of the exponential distribution

# Description

    float stats_dens_exponential(float $x, float $scale)

Returns the probability density at `x`, where the random variable follows the exponential distribution of which the scale is `scale`.

# Parameters

`x`  
The value at which the probability density is calculated

`scale`  
The scale of the distribution

# Return Values

The probability density at `x` or `false` for failure.
