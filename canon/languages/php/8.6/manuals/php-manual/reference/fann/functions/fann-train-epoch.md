<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-train-epoch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_train_epoch

Train one epoch with a set of training data

# Description

    float fann_train_epoch(resource $ann, resource $data)

Train one epoch with the training data stored in data. One epoch is where all of the training data is considered exactly once.

This function returns the MSE error as it is calculated either before or during the actual training. This is not the actual MSE after the training epoch, but since calculating this would require going through the entire training set once more, it is more than adequate to use this value during training.

The training algorithm used by this function is chosen by `fann_set_training_algorithm` function.

# Parameters

`ann`  

`data`  

# Return Values

The MSE, or `false` on error.

# See Also

`fann_train_on_data`, `fann_test_data`, `fann_get_MSE`, `fann_set_training_algorithm`
