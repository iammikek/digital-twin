<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-set-output-scaling-params.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_set_output_scaling_params

Calculate output scaling parameters for future use based on training data

# Description

    bool fann_set_output_scaling_params(resource $ann, resource $train_data, float $new_output_min, float $new_output_max)

Calculate output scaling parameters for future use based on training data.

# Parameters

`ann`  

`train_data`  

`new_output_min`  
The desired lower bound in output data after scaling (not strictly followed)

`new_output_max`  
The desired upper bound in output data after scaling (not strictly followed)

# Return Values

# See Also

`fann_set_input_scaling_params`
