<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-logistic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_logistic

Probability density function of the logistic distribution

# Description

    float stats_dens_logistic(float $x, float $ave, float $stdev)

Returns the probability density at `x`, where the random variable follows the logistic distribution of which the location parameter is `ave` and the scale parameter is `stdev`.

# Parameters

`x`  
The value at which the probability density is calculated

`ave`  
The location parameter of the distribution

`stdev`  
The shape parameter of the distribution

# Return Values

The probability density at `x` or `false` for failure.
