<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-rand-gen-noncentral-f.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_rand_gen_noncentral_f

Generates a random deviate from the noncentral F distribution

# Description

    float stats_rand_gen_noncentral_f(float $dfn, float $dfd, float $xnonc)

Returns a random deviate from the non-central F distribution where the degrees of freedoms are `dfn` (numerator) and `dfd` (denominator), and the non-centrality parameter is `xnonc`.

# Parameters

`dfn`  
The degrees of freedom of the numerator

`dfd`  
The degrees of freedom of the denominator

`xnonc`  
The non-centrality parameter

# Return Values

A random deviate
