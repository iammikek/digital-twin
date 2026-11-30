<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-max-cand-epochs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_max_cand_epochs

Returns the maximum candidate epochs

# Description

    int fann_get_cascade_max_cand_epochs(resource $ann)

The maximum candidate epochs determines the maximum number of epochs the input connections to the candidates may be trained before adding a new candidate neuron.

The default max candidate epochs is 150.

# Parameters

`ann`  

# Return Values

The maximum candidate epochs, or `false` on error.

# See Also

`fann_set_cascade_max_cand_epochs`
