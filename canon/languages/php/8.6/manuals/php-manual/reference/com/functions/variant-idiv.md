<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-idiv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_idiv

Converts variants to integers and then returns the result from dividing them

# Description

    variant variant_idiv(mixed $left, mixed $right)

Converts `left` and `right` to integer values, and then performs integer division.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

| If | Then |
|----|----|
| Both expressions are of the string, date, character, boolean type | Division and integer is returned |
| One expression is a string type and the other a character | Division |
| One expression is numeric and the other is a string | Division |
| Both expressions are numeric | Division |
| Either expression is NULL | NULL is returned |
| Both expressions are empty | A `com_exception` with code `DISP_E_DIVBYZERO` is thrown |

Variant Integer Division Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_div`
