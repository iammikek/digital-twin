<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-max-out-epochs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_max_out_epochs

Returns the maximum out epochs

# Description

    int fann_get_cascade_max_out_epochs(resource $ann)

The maximum out epochs determines the maximum number of epochs the output connections may be trained after adding a new candidate neuron.

The default max out epochs is 150.

# Parameters

`ann`  

# Return Values

The maximum out epochs, or `false` on error.

# See Also

`fann_set_cascade_max_out_epochs`
