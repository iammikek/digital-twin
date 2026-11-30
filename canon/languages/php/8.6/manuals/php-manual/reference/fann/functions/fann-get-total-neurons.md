<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-total-neurons.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_total_neurons

Get the total number of neurons in the entire network

# Description

    int fann_get_total_neurons(resource $ann)

Get the total number of neurons in the entire network. This number does also include the bias neurons, so a 2-4-2 network has 2+4+2 +2(bias) = 10 neurons.

# Parameters

`ann`  

# Return Values

Total number of neurons in the entire network, or `false` on error.
