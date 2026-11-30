<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-rprop-decrease-factor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_rprop_decrease_factor

Returns the decrease factor used during RPROP training

# Description

    float fann_get_rprop_decrease_factor(resource $ann)

The decrease factor is a value smaller than 1, which is used to decrease the step-size during RPROP training.

The default decrease factor is 0.5.

# Parameters

`ann`  

# Return Values

The decrease factor, or `false` on error.

# See Also

`fann_set_rprop_decrease_factor`
