<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-set-activation-steepness-layer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_set_activation_steepness_layer

Sets the activation steepness for all of the neurons in the supplied layer number

# Description

    bool fann_set_activation_steepness_layer(resource $ann, float $activation_steepness, int $layer)

Set the activation steepness for all of the neurons in layer number `layer`, counting the input layer as layer 0.

It is not possible to set activation steepness for the neurons in the input layer.

# Parameters

`ann`  

`activation_steepness`  
The activation steepness.

`layer`  
Layer number.

# Return Values

# See Also

`fann_set_activation_steepness`, `fann_set_activation_steepness_hidden`, `fann_set_activation_steepness_output`, `fann_get_activation_steepness`, `fann_set_activation_function`
