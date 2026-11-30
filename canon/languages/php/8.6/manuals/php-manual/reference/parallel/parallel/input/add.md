<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/input/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Events\Input::add

Inputs

# Description

    void parallel\Events\Input::add(string $target, mixed $value)

Shall set input for the given target

# Exceptions

> [!WARNING]
> Shall throw `parallel\Events\Input\Error\Existence` if input for target already exists.

> [!WARNING]
> Shall throw `parallel\Events\Input\Error\IllegalValue` if value is illegal (`object`, `null`).
