<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-div.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_div

Returns the result from dividing two variants

# Description

    variant variant_div(mixed $left, mixed $right)

Divides `left` by `right` and returns the result.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

| If | Then |
|----|----|
| Both expressions are of the string, date, character, boolean type | Double is returned |
| One expression is a string type and the other a character | Division and a double is returned |
| One expression is numeric and the other is a string | Division and a double is returned. |
| Both expressions are numeric | Division and a double is returned |
| Either expression is NULL | NULL is returned |
| `right` is empty and `left` is anything but empty | A `com_exception` with code `DISP_E_DIVBYZERO` is thrown |
| `left` is empty and `right` is anything but empty. | 0 as type double is returned |
| Both expressions are empty | A `com_exception` with code `DISP_E_OVERFLOW` is thrown |

Variant Division Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_idiv`
