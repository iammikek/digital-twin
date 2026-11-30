<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-xor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_xor

Performs a logical exclusion on two variants

# Description

    variant variant_xor(mixed $left, mixed $right)

Performs a logical exclusion.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

| If `left` is | If `right` is | then the result is |
|--------------|---------------|--------------------|
| `true`       | `true`        | `false`            |
| `true`       | `false`       | `true`             |
| `false`      | `true`        | `true`             |
| `false`      | `false`       | `false`            |
| `null`       | `null`        | `null`             |

Variant XOR Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_or`, `variant_and`
