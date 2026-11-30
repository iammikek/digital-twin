<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-activation-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_activation_function

Returns the activation function

# Description

    int fann_get_activation_function(resource $ann, int $layer, int $neuron)

Get the activation function for neuron number `neuron` in layer number `layer`, counting the input layer as layer 0.

It is not possible to get activation functions for the neurons in the input layer.

The return value is one of the [activation functions](#constants.fann-activation-funcs) constants.

# Parameters

`ann`  

`layer`  
Layer number.

`neuron`  
Neuron number.

# Return Values

[Activation functions](#constants.fann-activation-funcs) constant or -1 if the neuron is not defined in the neural network, or `false` on error.

# See Also

`fann_set_activation_function_layer`, `fann_set_activation_function_hidden`, `fann_set_activation_function_output`, `fann_set_activation_steepness`, `fann_set_activation_function`
