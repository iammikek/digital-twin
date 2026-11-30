<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-train-stop-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_train_stop_function

Returns the stop function used during training

# Description

    int fann_get_train_stop_function(resource $ann)

Returns the stop function used during training.

The stop functions are described further in [stop functions](#constants.fann-stopfunc) constants.

The default stop function is `FANN_STOPFUNC_MSE`.

# Parameters

`ann`  

# Return Values

The [stop function](#constants.fann-stopfunc) constant, or `false` on error.

# See Also

`fann_set_train_stop_function`
