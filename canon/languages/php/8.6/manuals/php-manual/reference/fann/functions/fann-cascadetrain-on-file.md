<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-cascadetrain-on-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_cascadetrain_on_file

Trains on an entire dataset read from file, for a period of time using the Cascade2 training algorithm

# Description

    bool fann_cascadetrain_on_file(resource $ann, string $filename, int $max_neurons, int $neurons_between_reports, float $desired_error)

Does the same as `fann_cascadetrain_on_data`, but reads the training data directly from a file.

# Parameters

`ann`  

`filename`  
A file containing the data for training.

`max_neurons`  
The maximum number of neurons to be added to neural network

`neurons_between_reports`  
The number of neurons between printing a status report. A value of zero means no reports should be printed.

`desired_error`  
The desired `fann_get_MSE` or `fann_get_bit_fail`, depending on which stop function is chosen by `fann_set_train_stop_function`.

# Return Values

# See Also

`fann_train_on_data`, `fann_cascadetrain_on_data`
