<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-cascade-activation-functions-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_cascade_activation_functions_count

Returns the number of cascade activation functions

# Description

    int fann_get_cascade_activation_functions_count(resource $ann)

The number of activation functions in the `fann_get_cascade_activation_functions` array.

The default number of activation functions is 6.

# Parameters

`ann`  

# Return Values

The number of cascade activation functions, or `false` on error.

# See Also

`fann_get_cascade_activation_functions`, `fann_set_cascade_activation_functions`
