<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/sync/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Sync::set

Access

# Description

    parallel\Sync::set(scalar $value)

Shall atomically set the value of the synchronization object

# Exceptions

> [!WARNING]
> Shall throw `parallel\Sync\Error\IllegalValue` if `value` is non-scalar.
