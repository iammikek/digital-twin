<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-create-shortcut.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_create_shortcut

Creates a standard backpropagation neural network which is not fully connected and has shortcut connections

# Description

    resource fann_create_shortcut(int $num_layers, int $num_neurons1, int $num_neurons2, int $num_neuronsN)

Creates a standard backpropagation neural network, which is not fully connected and which also has shortcut connections.

Shortcut connections are connections that skip layers. A fully connected network with shortcut connections, is a network where all neurons are connected to all neurons in later layers. Including direct connections from the input layer to the output layer.

# Parameters

`num_layers`  
The total number of layers including the input and the output layer.

`num_neurons1`  
Number of neurons in the first layer.

`num_neurons2`  
Number of neurons in the second layer.

`num_neuronsN`  
Number of neurons in other layers.

# Return Values

Returns a neural network resource on success, or `false` on error.

# See Also

`fann_create_shortcut_array`, `fann_create_sparse`, `fann_create_standard`
