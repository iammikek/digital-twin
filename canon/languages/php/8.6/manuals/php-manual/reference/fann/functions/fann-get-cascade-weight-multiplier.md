<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-weight-multiplier.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_weight_multiplier

Returns the weight multiplier

# Description

    float fann_get_cascade_weight_multiplier(resource $ann)

The weight multiplier is a parameter which is used to multiply the weights from the candidate neuron before adding the neuron to the neural network. This parameter is usually between 0 and 1, and is used to make the training a bit less aggressive.

The default weight multiplier is 0.4.

# Parameters

`ann`  

# Return Values

The weight multiplier, or `false` on error.

# See Also

`fann_set_cascade_weight_multiplier`
