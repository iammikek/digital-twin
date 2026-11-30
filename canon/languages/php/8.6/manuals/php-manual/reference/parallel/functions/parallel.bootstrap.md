<!-- Source: PHP Documentation, php/doc-en, reference/parallel/functions/parallel.bootstrap.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\bootstrap

Bootstrapping

# Description

    void parallel\bootstrap(string $file)

Shall use the provided `file` to bootstrap all runtimes created for automatic scheduling via `parallel\run`.

# Parameters

`file`  
Path to the file to bootstrap all runtimes.

# Return Values

# Errors/Exceptions

> [!WARNING]
> Shall throw `parallel\Runtime\Error\Bootstrap` if previously called for this process.

> [!WARNING]
> Shall throw `parallel\Runtime\Error\Bootstrap` if called after `parallel\run`.

# See Also
