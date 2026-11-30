<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-output-stagnation-epochs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_output_stagnation_epochs

Returns the number of cascade output stagnation epochs

# Description

    int fann_get_cascade_output_stagnation_epochs(resource $ann)

The number of cascade output stagnation epochs determines the number of epochs training is allowed to continue without changing the MSE by a fraction of `fann_get_cascade_output_change_fraction`.

See more info about this parameter in `fann_get_cascade_output_change_fraction`.

The default number of cascade output stagnation epochs is 12.

# Parameters

`ann`  

# Return Values

The number of cascade output stagnation epochs, or `false` on error.

# See Also

`fann_set_cascade_output_stagnation_epochs`, `fann_get_cascade_output_change_fraction`
