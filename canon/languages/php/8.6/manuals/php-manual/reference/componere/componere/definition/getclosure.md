<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/definition/getclosure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Definition::getClosure

Get Closure

# Description

    Closure Componere\Definition::getClosure(string $name)

Shall return a Closure for the method specified by name

# Parameters

`name`  
The case insensitive name of the method

# Return Values

A Closure bound to the correct scope

# Exceptions

> [!WARNING]
> Shall throw `RuntimeException` if `Definition` was registered

> [!WARNING]
> Shall throw `RuntimeException` if `name` could not be found
