<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-cdf-logistic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_cdf_logistic

Calculates any one parameter of the logistic distribution given values for the others

# Description

    float stats_cdf_logistic(float $par1, float $par2, float $par3, int $which)

Returns the cumulative distribution function, its inverse, or one of its parameters, of the logistic distribution. The kind of the return value and parameters (`par1`, `par2`, and `par3`) are determined by `which`.

The following table lists the return value and parameters by `which`. CDF, x, mu, and s denotes cumulative distribution function, the value of the random variable, and the location and the scale parameter of the logistic distribution, respectively.

| `which` | Return value | `par1` | `par2` | `par3` |
|---------|--------------|--------|--------|--------|
| 1       | CDF          | x      | mu     | s      |
| 2       | x            | CDF    | mu     | s      |
| 3       | mu           | x      | CDF    | s      |
| 4       | s            | x      | CDF    | mu     |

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

Returns CDF, x, mu, or s, determined by `which`.
