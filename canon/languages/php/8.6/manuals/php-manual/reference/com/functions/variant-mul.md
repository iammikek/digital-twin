<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-mul.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_mul

Multiplies the values of the two variants

# Description

    variant variant_mul(mixed $left, mixed $right)

Multiplies `left` by `right`.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

Boolean values are converted to -1 for `false` and 0 for `true`.

# Return Values

| If | Then |
|----|----|
| Both expressions are of the string, date, character, boolean type | Multiplication |
| One expression is a string type and the other a character | Multiplication |
| One expression is numeric and the other is a string | Multiplication |
| Both expressions are numeric | Multiplication |
| Either expression is NULL | NULL is returned |
| Both expressions are empty | Empty string is returned |

Variant Multiplication Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_div`, `variant_idiv`
