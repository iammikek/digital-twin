<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-learning-momentum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_learning_momentum

Returns the learning momentum

# Description

    float fann_get_learning_momentum(resource $ann)

The learning momentum can be used to speed up `FANN_TRAIN_INCREMENTAL` training. A too high momentum will however not benefit training. Setting momentum to 0 will be the same as not using the momentum parameter. The recommended value of this parameter is between 0.0 and 1.0.

The default momentum is 0.

# Parameters

`ann`  

# Return Values

The learning momentum, or `false` on error.

# See Also

`fann_set_learning_momentum`, `fann_set_training_algorithm`
