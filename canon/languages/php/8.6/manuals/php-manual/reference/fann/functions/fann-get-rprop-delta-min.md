<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-rprop-delta-min.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_rprop_delta_min

Returns the minimum step-size

# Description

    float fann_get_rprop_delta_min(resource $ann)

The minimum step-size is a small positive number determining how small the minimum step-size may be.

The default value delta min is 0.0.

# Parameters

`ann`  

# Return Values

The minimum step-size, or `false` on error.

# See Also

`fann_set_rprop_delta_min`
