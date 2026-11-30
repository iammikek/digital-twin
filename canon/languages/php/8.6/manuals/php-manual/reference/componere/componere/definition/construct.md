<!-- Source: PHP Documentation, php/doc-en, reference/componere/componere/definition/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\Definition::\_\_construct

Definition Construction

# Description

public

Componere\Definition::\_\_construct

string

name

public

Componere\Definition::\_\_construct

string

name

string

parent

public

Componere\Definition::\_\_construct

string

name

array

interfaces

public

Componere\Definition::\_\_construct

string

name

string

parent

array

interfaces

# Parameters

`name`  
A case insensitive class name

`parent`  
A case insensitive class name

`interfaces`  
An array of case insensitive class names

# Exceptions

> [!WARNING]
> Shall throw `InvalidArgumentException` if an attempt is made to replace an internal class

> [!WARNING]
> Shall throw `InvalidArgumentException` if an attempt is made to replace an interface

> [!WARNING]
> Shall throw `InvalidArgumentException` if an attempt is made to replace a trait

> [!WARNING]
> Shall throw `RuntimeException` if a class in `interfaces` cannot be found

> [!WARNING]
> Shall throw `RuntimeException` if a class in `interfaces` is not an interface
