<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-variance.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_variance

Returns the variance

# Description

    float stats_variance(array $a, [bool $sample = false])

Returns the variance of the values in `a`.

# Parameters

`a`  
The array of data to find the standard deviation for. Note that all values of the array will be cast to `float`.

`sample`  
Indicates if `a` represents a sample of the population; defaults to `false`.

# Return Values

Returns the variance on success; `false` on failure.
