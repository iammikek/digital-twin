<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-train.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_train

Train one iteration with a set of inputs, and a set of desired outputs

# Description

    bool fann_train(resource $ann, array $input, array $desired_output)

Train one iteration with a set of inputs, and a set of desired outputs. This training is always incremental training, since only one pattern is presented.

# Parameters

`ann`  

`input`  
An array of inputs. This array must be exactly `fann_get_num_input` long.

`desired_output`  
An array of desired outputs. This array must be exactly `fann_get_num_output` long.

# Return Values

# See Also

`fann_train_on_data`, `fann_train_epoch`, `fann_get_num_input`, `fann_get_num_output`
