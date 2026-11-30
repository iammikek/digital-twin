<!-- Source: PHP Documentation, php/doc-en, language/predefined/attributes/attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Attributes offer the ability to add structured, machine-readable metadata information on declarations in code: Classes, methods, functions, parameters, properties and class constants can be the target of an attribute. The metadata defined by attributes can then be inspected at runtime using the [Reflection APIs](#book.reflection). Attributes could therefore be thought of as a configuration language embedded directly into code.

</div>

# Class synopsis

<div role="class" data-wrapper="1" role="attribute">

\#\[\Attribute(\Attribute::TARGET_CLASS)\]

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Attribute

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_CLASS

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_FUNCTION

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_METHOD

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_PROPERTY

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_CLASS_CONSTANT

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_PARAMETER

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_CONSTANT

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::TARGET_ALL

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Attribute::IS_REPEATABLE

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

flags

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Attribute::TARGET_CLASS`  

`Attribute::TARGET_FUNCTION`  

`Attribute::TARGET_METHOD`  

`Attribute::TARGET_PROPERTY`  

`Attribute::TARGET_CLASS_CONSTANT`  

`Attribute::TARGET_PARAMETER`  

`Attribute::TARGET_CONSTANT`  

`Attribute::TARGET_ALL`  

`Attribute::IS_REPEATABLE`  

</div>

# Properties

<div data-wrapper="1" role="class">

`flags`  

</div>

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Added `Attribute::TARGET_CONSTANT`. Applying `#[\Attribute]` to an abstract class, enum, interface, or trait now triggers a compile-time error (previously it was only reported at runtime when ReflectionAttribute::newInstance was called). |

# See Also

<div data-wrapper="1" role="class">

[Attributes overview](#language.attributes)

</div>
