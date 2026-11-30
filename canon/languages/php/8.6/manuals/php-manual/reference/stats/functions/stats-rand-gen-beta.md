<!-- Source: PHP Documentation, php/doc-en, reference/stats/functions/stats-rand-gen-beta.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stats_rand_gen_beta

Generates a random deviate from the beta distribution

# Description

    float stats_rand_gen_beta(float $a, float $b)

Returns a random deviate from the beta distribution with parameters A and B. The density of the beta is x^(a-1) \* (1-x)^(b-1) / B(a,b) for 0 \< x \<. Method R. C. H. Cheng.

# Parameters

`a`  
The shape parameter of the beta distribution

`b`  
The shape parameter of the beta distribution

# Return Values

A random deviate
