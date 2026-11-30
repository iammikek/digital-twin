<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/definition/addproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Definition::addProperty

Add Property

# Description

    Definition Componere\Definition::addProperty(string $name, Componere\Value $value)

Shall declare a class property on the current Definition

# Parameters

`name`  
The case sensitive name for the property

`value`  
The default Value for the property

# Return Values

The current Definition

# Exceptions

> [!WARNING]
> Shall throw `RuntimeException` if `Definition` was registered

> [!WARNING]
> Shall throw `RuntimeException` if `name` is already declared as a property
