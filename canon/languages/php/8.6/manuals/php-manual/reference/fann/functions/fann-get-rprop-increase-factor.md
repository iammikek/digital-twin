<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-rprop-increase-factor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_rprop_increase_factor

Returns the increase factor used during RPROP training

# Description

    float fann_get_rprop_increase_factor(resource $ann)

The increase factor is a value larger than 1, which is used to increase the step-size during RPROP training.

The default increase factor is 1.2.

# Parameters

`ann`  

# Return Values

The increase factor, or `false` on error.

# See Also

`fann_set_rprop_increase_factor`
