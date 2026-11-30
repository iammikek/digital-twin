<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-set-train-error-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_set_train_error_function

Sets the error function used during training

# Description

    bool fann_set_train_error_function(resource $ann, int $error_function)

Sets the error function used during training.

The error functions are described further in [error functions](#constants.fann-errorfunc) constants.

# Parameters

`ann`  

`error_function`  
The [error function](#constants.fann-errorfunc) constant

# Return Values

# See Also

`fann_get_train_error_function`
