<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-read-train-from-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_read_train_from_file

Reads a file that stores training data

# Description

    resource fann_read_train_from_file(string $filename)

Reads a file that stores training data.

# Parameters

`filename`  
The input file in the following format:

```
num_train_data num_input num_output
inputdata separated by space
outputdata separated by space

.
.
.

inputdata separated by space
outputdata separated by space

     
```

# Return Values

# Examples

<div class="example">

<div class="title">

fann_read_train_from_file example

</div>

```
<?php
$train_data = fann_read_train_from_file("xor.data");
if ($train_data) {
    // Do something with $train_data for XOR function
}
?>

    
```

Contents of xor.data

```
4 2 1
-1 -1
-1
-1 1
1
1 -1
1
1 1
-1

    
```

</div>

# See Also

`fann_train_on_data`, `fann_destroy_train`, `fann_save_train`
