<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-dens-chisquare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_dens_chisquare

Probability density function of the chi-square distribution

# Description

    float stats_dens_chisquare(float $x, float $dfr)

Returns the probability density at `x`, where the random variable follows the chi-square distribution of which the degree of freedom is `dfr`.

# Parameters

`x`  
The value at which the probability density is calculated

`dfr`  
The degree of freedom of the distribution

# Return Values

The probability density at `x` or `false` for failure.
