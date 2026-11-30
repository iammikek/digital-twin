<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/definition/addconstant.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Definition::addConstant

Add Constant

# Description

    Definition Componere\Definition::addConstant(string $name, Componere\Value $value)

Shall declare a class constant on the current Definition

# Parameters

`name`  
The case sensitive name for the constant

`value`  
The Value for the constant, must not be undefined or static

# Return Values

The current Definition

# Exceptions

> [!WARNING]
> Shall throw `RuntimeException` if `Definition` was registered

> [!WARNING]
> Shall throw `RuntimeException` if `name` is already declared as a constant

> [!WARNING]
> Shall throw `RuntimeException` if `value` is static

> [!WARNING]
> Shall throw `RuntimeException` if `value` is undefined
