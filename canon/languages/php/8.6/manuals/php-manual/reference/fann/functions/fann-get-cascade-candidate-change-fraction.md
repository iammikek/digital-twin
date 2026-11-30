<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-candidate-change-fraction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_candidate_change_fraction

Returns the cascade candidate change fraction

# Description

    float fann_get_cascade_candidate_change_fraction(resource $ann)

The cascade candidate change fraction is a number between 0 and 1 determining how large a fraction the `fann_get_MSE` value should change within `fann_get_cascade_candidate_stagnation_epochs` during training of the candidate neurons, in order for the training not to stagnate. If the training stagnates, the training of the candidate neurons will be ended and the best candidate will be selected.

It means that if the MSE does not change by a fraction of `fann_get_cascade_candidate_change_fraction` during a period of `fann_get_cascade_candidate_stagnation_epochs`, the training of the candidate neurons is stopped because the training has stagnated.

If the cascade candidate change fraction is low, the candidate neurons will be trained more and if the fraction is high they will be trained less.

The default cascade candidate change fraction is 0.01, which is equivalent to a 1% change in MSE.

# Parameters

`ann`  

# Return Values

The cascade candidate change fraction, or `false` on error.

# See Also

`fann_set_cascade_candidate_change_fraction`, `fann_get_MSE`, `fann_get_cascade_candidate_stagnation_epochs`
