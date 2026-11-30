<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-int.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_int

Returns the integer portion of a variant

# Description

    variant variant_int(mixed $value)

Gets the integer portion of a variant.

# Parameters

`value`  
The variant.

# Return Values

If `value` is negative, then the first negative integer less than or equal to the variant is returned, otherwise returns the integer portion of the value of `value`.

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_fix`, `variant_round`, `floor`, `ceil`, `round`
