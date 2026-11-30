<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-create-standard-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_create_standard_array

Creates a standard fully connected backpropagation neural network using an array of layer sizes

# Description

    resource fann_create_standard_array(int $num_layers, array $layers)

Creates a standard fully connected backpropagation neural network.

There will be a bias neuron in each layer (except the output layer), and this bias neuron will be connected to all neurons in the next layer. When running the network, the bias nodes always emits 1.

To destroy a neural network use the `fann_destroy` function.

# Parameters

`num_layers`  
The total number of layers including the input and the output layer.

`layers`  
An array of layer sizes.

# Return Values

Returns a neural network resource on success, or `false` on error.

# See Also

`fann_create_standard`, `fann_create_sparse`, `fann_create_shortcut`
