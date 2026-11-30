<!-- Source: PHP Documentation, php/doc-en, reference/fann/functions/fann-get-bit-fail-limit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fann_get_bit_fail_limit

Returns the bit fail limit used during training

# Description

    float fann_get_bit_fail_limit(resource $ann)

Returns the bit fail limit used during training.

The bit fail limit is used during training where the [stop function](#constants.fann-stopfunc) is set to `FANN_STOPFUNC_BIT`.

The limit is the maximum accepted difference between the desired output and the actual output during training. Each output that diverges more than this limit is counted as an error bit. This difference is divided by two when dealing with symmetric activation functions, so that symmetric and not symmetric activation functions can use the same limit.

The default bit fail limit is 0.35.

# Parameters

`ann`  

# Return Values

The bit fail limit, or `false` on error.

# See Also

`fann_set_bit_fail_limit`
