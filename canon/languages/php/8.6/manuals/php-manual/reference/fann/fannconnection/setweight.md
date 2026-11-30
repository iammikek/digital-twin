<!-- Source: PHP Documentation, php/doc-en, reference/fann/fannconnection/setweight.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FANNConnection::setWeight

Sets the connections weight

# Description

    void FANNConnection::setWeight(float $weight)

Sets the connection weight.

This method is different than `fann_set_weight`. It does not update the weight value in the network. The network value is updated only after calling `fann_set_weight_array`.

# Parameters

`weight`  
The connection weight.

# Return Values
