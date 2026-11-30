<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/runtime/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Runtime::\_\_construct

Runtime Construction

# Description

public

parallel\Runtime::\_\_construct

Shall construct a new runtime without bootstrapping.

public

parallel\Runtime::\_\_construct

string

bootstrap

Shall construct a bootstrapped runtime.

# Parameters

`bootstrap`  
The location of a bootstrap file, generally an autoloader.

# Exceptions

> [!WARNING]
> Shall throw `parallel\Runtime\Error` if thread could not be created

> [!WARNING]
> Shall throw `parallel\Runtime\Bootstrap` if bootstrapping failed
