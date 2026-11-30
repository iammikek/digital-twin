<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-train-error-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_train_error_function

Returns the error function used during training

# Description

    int fann_get_train_error_function(resource $ann)

Returns the error function used during training.

The error functions are described further in [error functions](#constants.fann-errorfunc) constants.

The default error function is `FANN_ERRORFUNC_TANH`.

# Parameters

`ann`  

# Return Values

The [error function](#constants.fann-errorfunc) constant, or `false` on error.

# See Also

`fann_set_train_error_function`
