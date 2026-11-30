<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-and.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_and

Performs a bitwise AND operation between two variants

# Description

    variant variant_and(mixed $left, mixed $right)

Performs a bitwise AND operation. Note that this is slightly different from a regular AND operation.

# Parameters

`left`  
The left operand.

`right`  
The right operand.

# Return Values

| If `left` is | If `right` is | then the result is |
|--------------|---------------|--------------------|
| `true`       | `true`        | `true`             |
| `true`       | `false`       | `false`            |
| `true`       | `null`        | `null`             |
| `false`      | `true`        | `false`            |
| `false`      | `false`       | `false`            |
| `false`      | `null`        | `false`            |
| `null`       | `true`        | `null`             |
| `null`       | `false`       | `false`            |
| `null`       | `null`        | `null`             |

Variant AND Rules

# Errors/Exceptions

Throws a `com_exception` on failure.

# See Also

`variant_or`
