<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-test.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_test

Test with a set of inputs, and a set of desired outputs

# Description

    array fann_test(resource $ann, array $input, array $desired_output)

Test with a set of inputs, and a set of desired outputs. This operation updates the mean square error, but does not change the network in any way.

# Parameters

`ann`  

`input`  
An array of inputs. This array must be exactly `fann_get_num_input` long.

`desired_output`  
An array of desired outputs. This array must be exactly `fann_get_num_output` long.

# Return Values

Returns test outputs on success, or `false` on error.

# See Also

`fann_test_data`, `fann_train`, `fann_get_num_input`, `fann_get_num_output`
