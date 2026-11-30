<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-layer-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_layer_array

Get the number of neurons in each layer in the network

# Description

    array fann_get_layer_array(resource $ann)

Get the number of neurons in each layer in the neural network.

Bias is not included so the layers match the fann_create functions.

# Parameters

`ann`  

# Return Values

An array of numbers of neurons in each layer
