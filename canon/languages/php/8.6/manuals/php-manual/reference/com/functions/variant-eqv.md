<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-eqv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_eqv

Performs a bitwise equivalence on two variants

# Description

    variant variant_eqv(mixed $left, mixed $right)

Performs a bitwise equivalence on two variants.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

If each bit in `left` is equal to the corresponding bit in `right` then `true` is returned, otherwise `false` is returned.

# Errors/Exceptions

Throws a `com_exception` on failure.
