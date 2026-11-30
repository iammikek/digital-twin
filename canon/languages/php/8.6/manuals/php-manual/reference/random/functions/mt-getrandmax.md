<!-- Source: PHP Documentation, php/doc-en, reference/random/functions/mt-getrandmax.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mt_getrandmax

Show largest possible random value

# Description

    int mt_getrandmax()

Returns the maximum value that can be returned by a call to `mt_rand`.

# Parameters

# Return Values

Returns the maximum random value returned by a call to `mt_rand` without arguments, which is the maximum value that can be used for its `max` parameter without the result being scaled up (and therefore less random).

# See Also

`mt_rand`, `mt_srand`, `getrandmax`
