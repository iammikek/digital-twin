<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-subset-train-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_subset_train_data

Returns an copy of a subset of the train data

# Description

    resource fann_subset_train_data(resource $data, int $pos, int $length)

Returns an copy of a subset of the train data `resource`, starting at position `pos` and `length` elements forward.

The `fann_subset_train_data(train_data, 0, fann_length_train_data(train_data))` do the same as `fann_duplicate_train_data`

# Parameters

`data`  

`pos`  
Starting position.

`length`  
The number of copied elements.

# Return Values

# See Also

`fann_duplicate_train_data`
