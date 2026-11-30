<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-rprop-delta-max.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_rprop_delta_max

Returns the maximum step-size

# Description

    float fann_get_rprop_delta_max(resource $ann)

The maximum step-size is a positive number determining how large the maximum step-size may be.

The default delta max is 50.0.

# Parameters

`ann`  

# Return Values

The maximum step-size, or `false` on error.

# See Also

`fann_set_rprop_delta_max`, `fann_get_rprop_delta_min`
