<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionAttribute` class provides information about an [Attribute](#language.attributes).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ReflectionAttribute

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Reflector

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

ReflectionAttribute::IS_INSTANCEOF

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

name

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`name`  
The name of the attribute.

</div>

# Predefined Constants

## ReflectionAttribute Flags

<div data-wrapper="1" role="class">

`ReflectionAttribute::IS_INSTANCEOF` `int`  
Retrieve attributes using an `instanceof` check. Used as the `flags` argument of ReflectionClass::getAttributes and the equivalent methods of the other reflection classes. When set, the `name` argument matches attributes whose class is the given class or a subclass of it, or implements the given interface, instead of only matching the exact class name.

</div>

> [!NOTE]
> The values of these constants may change between PHP versions. It is recommended to always use the constants and not rely on the values directly.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.4.0   | All class constants are now typed. |
| 8.4.0   | Added ReflectionAttribute::\$name. |
