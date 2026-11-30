<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-imp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_imp

Performs a bitwise implication on two variants

# Description

    variant variant_imp(mixed $left, mixed $right)

Performs a bitwise implication operation.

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
| `true`       | `null`        | `true`             |
| `false`      | `true`        | `true`             |
| `false`      | `false`       | `true`             |
| `false`      | `null`        | `true`             |
| `null`       | `true`        | `true`             |
| `null`       | `false`       | `null`             |
| `null`       | `null`        | `null`             |

Variant Implication Table

# Errors/Exceptions

Throws a `com_exception` on failure.
