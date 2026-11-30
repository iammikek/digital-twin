<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-cat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_cat

Concatenates two variant values together and returns the result

# Description

    variant variant_cat(mixed $left, mixed $right)

Concatenates `left` with `right` and returns the result.

This function is notionally equivalent to `left` `.` `right`.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

Returns the result of the concatenation.

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

[???](#language.operators.string) for the string concatenation operator
