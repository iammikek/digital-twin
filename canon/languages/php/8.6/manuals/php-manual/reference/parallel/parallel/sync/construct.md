<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/sync/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Sync::\_\_construct

Construction

# Description

    parallel\Sync::__construct()

Shall construct a new synchronization object with no value

    parallel\Sync::__construct(scalar $value)

Shall construct a new synchronization object containing the given scalar value

# Exceptions

> [!WARNING]
> Shall throw `parallel\Sync\Error\IllegalValue` if `value` is non-scalar.
