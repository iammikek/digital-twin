<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-or.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_or

Performs a logical disjunction on two variants

# Description

    variant variant_or(mixed $left, mixed $right)

Performs a bitwise OR operation. Note that this is slightly different from a regular OR operation.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

| If `left` is | If `right` is | then the result is |
|--------------|---------------|--------------------|
| `true`       | `true`        | `true`             |
| `true`       | `false`       | `true`             |
| `true`       | `null`        | `true`             |
| `false`      | `true`        | `true`             |
| `false`      | `false`       | `false`            |
| `false`      | `null`        | `null`             |
| `null`       | `true`        | `true`             |
| `null`       | `false`       | `null`             |
| `null`       | `null`        | `null`             |

Variant OR Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_and`, `variant_xor`
