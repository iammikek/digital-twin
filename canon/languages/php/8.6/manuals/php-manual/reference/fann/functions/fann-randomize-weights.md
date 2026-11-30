<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-randomize-weights.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_randomize_weights

Give each connection a random weight between min_weight and max_weight

# Description

    bool fann_randomize_weights(resource $ann, float $min_weight, float $max_weight)

Give each connection a random weight between `min_weight` and `max_weight`

From the beginning the weights are random between -0.1 and 0.1.

# Parameters

`ann`  

`min_weight`  
Minimum weight value

`max_weight`  
Maximum weight value

# Return Values

# See Also

`fann_init_weights`
