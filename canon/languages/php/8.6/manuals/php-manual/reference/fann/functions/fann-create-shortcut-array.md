<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-create-shortcut-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_create_shortcut_array

Creates a standard backpropagation neural network which is not fully connected and has shortcut connections

# Description

    resource fann_create_shortcut_array(int $num_layers, array $layers)

Creates a standard backpropagation neural network which is not fully connected and has shortcut connections using an array of layers sizes.

# Parameters

`num_layers`  
The total number of layers including the input and the output layer.

`layers`  
An array of layers sizes.

# Return Values

Returns a neural network resource on success, or `false` on error.

# See Also

`fann_create_shortcut`, `fann_create_sparse`, `fann_create_standard`
