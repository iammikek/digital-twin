<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-learning-rate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_learning_rate

Returns the learning rate

# Description

    float fann_get_learning_rate(resource $ann)

The learning rate is used to determine how aggressive training should be for some of the training algorithms (`FANN_TRAIN_INCREMENTAL`, `FANN_TRAIN_BATCH`, `FANN_TRAIN_QUICKPROP`). Do however note that it is not used in `FANN_TRAIN_RPROP`.

The default learning rate is 0.7.

# Parameters

`ann`  

# Return Values

The learning rate, or `false` on error.

# See Also

`fann_set_learning_rate`, `fann_set_training_algorithm`
