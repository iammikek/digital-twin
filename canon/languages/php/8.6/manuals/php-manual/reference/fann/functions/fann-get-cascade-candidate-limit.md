<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-candidate-limit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_candidate_limit

Return the candidate limit

# Description

    float fann_get_cascade_candidate_limit(resource $ann)

The candidate limit is a limit for how much the candidate neuron may be trained. The limit is a limit on the proportion between the MSE and candidate score.

Set this to a lower value to avoid overfitting and to a higher if overfitting is not a problem.

The default candidate limit is 1000.0.

# Parameters

`ann`  

# Return Values

The candidate limit, or `false` on error.

# See Also

`fann_set_cascade_candidate_limit`
