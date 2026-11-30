<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/patch/getclosure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Patch::getClosure

Get Closure

# Description

    Closure Componere\Patch::getClosure(string $name)

Shall return a Closure for the method specified by name

# Parameters

`name`  
The case insensitive name of the method

# Return Values

A Closure bound to the correct scope and object

# Exceptions

> [!WARNING]
> Shall throw `RuntimeException` if `name` could not be found
