<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-rprop-delta-zero.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_rprop_delta_zero

Returns the initial step-size

# Description

    int fann_get_rprop_delta_zero(resource $ann)

The initial step-size is a positive number determining the initial step size.

The default delta zero is 0.1.

# Parameters

`ann`  

# Return Values

The initial step-size, or `false` on error.

# See Also

`fann_set_rprop_delta_zero`, `fann_get_rprop_delta_min`, `fann_get_rprop_delta_max`
