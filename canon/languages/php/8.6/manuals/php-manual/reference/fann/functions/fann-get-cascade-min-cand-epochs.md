<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-min-cand-epochs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_min_cand_epochs

Returns the minimum candidate epochs

# Description

    int fann_get_cascade_min_cand_epochs(resource $ann)

The minimum candidate epochs determines the minimum number of epochs the input connections to the candidates may be trained before adding a new candidate neuron.

The default min candidate epochs is 50.

# Parameters

`ann`  

# Return Values

The minimum candidate epochs, or `false` on error.

# Notes

# See Also

`fann_set_cascade_min_cand_epochs`
