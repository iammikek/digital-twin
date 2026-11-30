<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-sub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_sub

Subtracts the value of the right variant from the left variant value

# Description

    variant variant_sub(mixed $left, mixed $right)

Subtracts `right` from `left`.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

| If | Then |
|----|----|
| Both expressions are of the string type | Subtraction |
| One expression is a string type and the other a character | Subtraction |
| One expression is numeric and the other is a string | Subtraction. |
| Both expressions are numeric | Subtraction |
| Either expression is NULL | NULL is returned |
| Both expressions are empty | Empty string is returned |

Variant Subtraction Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_add`
