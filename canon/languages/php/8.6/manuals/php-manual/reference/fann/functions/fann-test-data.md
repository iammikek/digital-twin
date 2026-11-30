<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-test-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_test_data

Test a set of training data and calculates the MSE for the training data

# Description

    float fann_test_data(resource $ann, resource $data)

Test a set of training data and calculates the MSE for the training data.

This function updates the MSE and the bit fail values.

# Parameters

`ann`  

`data`  

# Return Values

The updated MSE, or `false` on error.

# See Also

`fann_train_on_data`, `fann_train_epoch`, `fann_get_bit_fail`, `fann_get_MSE`, `fann_set_training_algorithm`
