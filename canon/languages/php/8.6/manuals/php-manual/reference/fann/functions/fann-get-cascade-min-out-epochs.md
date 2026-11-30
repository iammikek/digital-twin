<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-min-out-epochs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_min_out_epochs

Returns the minimum out epochs

# Description

    int fann_get_cascade_min_out_epochs(resource $ann)

The minimum out epochs determines the minimum number of epochs the output connections must be trained after adding a new candidate neuron.

The default min out epochs is 50.

# Parameters

`ann`  

# Return Values

The minimum out epochs, or `false` on error.

# Notes

# See Also

`fann_set_cascade_min_out_epochs`
