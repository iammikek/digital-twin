<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-training-algorithm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_training_algorithm

Returns the training algorithm

# Description

    int fann_get_training_algorithm(resource $ann)

Returns the training algorithm. This training algorithm is used by `fann_train_on_data` and associated functions.

Note that this algorithm is also used during `fann_cascadetrain_on_data`, although only `FANN_TRAIN_RPROP` and `FANN_TRAIN_QUICKPROP` is allowed during cascade training.

# Parameters

`ann`  

# Return Values

[Training algorithm](#constants.fann-train) constant, or `false` on error.

# See Also

`fann_set_training_algorithm`
