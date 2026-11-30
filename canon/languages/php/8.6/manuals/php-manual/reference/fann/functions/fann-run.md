<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-run.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_run

Will run input through the neural network

# Description

    array fann_run(resource $ann, array $input)

Will run input through the neural network, returning an array of outputs, the number of which being equal to the number of neurons in the output layer.

# Parameters

`ann`  

`input`  
Array of input values

# Return Values

Array of output values, or `false` on error
