<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-set-weight-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_set_weight_array

Set connections in the network

# Description

    bool fann_set_weight_array(resource $ann, array $connections)

Set connections in the network.

Only the weights can be changed, connections and weights are ignored if they do not already exist in the network.

# Parameters

`ann`  

`connections`  
An array of `FANNConnection` objects

# Return Values
