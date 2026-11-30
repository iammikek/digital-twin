<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/abstract/definition/addmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Abstract\Definition::addMethod

Add Method

# Description

    Definition Componere\Abstract\Definition::addMethod(string $name, Componere\Method $method)

Shall create or override a method on the current definition.

# Parameters

`name`  
The case insensitive name for method

`method`  
`Componere\Method` not previously added to another `Definition`

# Return Values

The current Definition

# Exceptions

> [!WARNING]
> Shall throw `RuntimeException` if `Definition` was registered

> [!WARNING]
> Shall throw `RuntimeException` if Method was added to another Definition
