<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_add

"Adds" two variant values together and returns the result

# Description

    variant variant_add(mixed $left, mixed $right)

Adds `left` to `right` using the following rules (taken from the MSDN library), which correspond to those of Visual Basic:

| If | Then |
|----|----|
| Both expressions are of the string type | Concatenation |
| One expression is a string type and the other a character | Addition |
| One expression is numeric and the other is a string | Addition |
| Both expressions are numeric | Addition |
| Either expression is NULL | NULL is returned |
| Both expressions are empty | Integer subtype is returned |

Variant Addition Rules

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

Returns the result.

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_sub`
