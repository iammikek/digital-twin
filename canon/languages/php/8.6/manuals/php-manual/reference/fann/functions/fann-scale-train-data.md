<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-scale-train-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_scale_train_data

Scales the inputs and outputs in the training data to the specified range

# Description

    bool fann_scale_train_data(resource $train_data, float $new_min, float $new_max)

Scales the inputs and outputs in the training data to the specified range.

# Parameters

`train_data`  

`new_min`  
New minimum after scaling inputs and outputs in training data.

`new_max`  
New maximum after scaling inputs and outputs in training data.

# Return Values

# See Also

`fann_scale_output_train_data`, `fann_scale_input_train_data`
