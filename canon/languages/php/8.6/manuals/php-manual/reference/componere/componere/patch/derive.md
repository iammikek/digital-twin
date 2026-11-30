<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/patch/derive.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Patch::derive

Patch Derivation

# Description

    Patch Componere\Patch::derive(object $instance)

Shall derive a `Patch` for the given `instance`

# Parameters

`instance`  
The target for the derived Patch

# Return Values

`Patch` for `instance` derived from the current `Patch`

# Exceptions

> [!WARNING]
> Shall throw `InvalidArgumentException` if `instance` is not compatible
