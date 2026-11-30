<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionClass` class reports information about a class.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ReflectionClass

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

ReflectionClass::IS_IMPLICIT_ABSTRACT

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

ReflectionClass::IS_EXPLICIT_ABSTRACT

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

ReflectionClass::IS_FINAL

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

ReflectionClass::IS_READONLY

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

ReflectionClass::SKIP_INITIALIZATION_ON_SERIALIZE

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

ReflectionClass::SKIP_DESTRUCTOR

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
Name of the class. Read-only, throws `ReflectionException` in attempt to write.

</div>

# Predefined Constants

## ReflectionClass Modifiers

<div data-wrapper="1" role="class">

`ReflectionClass::IS_IMPLICIT_ABSTRACT` `int`  
Indicates the class is [ abstract](#language.oop5.abstract) because it has some abstract methods.

`ReflectionClass::IS_EXPLICIT_ABSTRACT` `int`  
Indicates the class is [ abstract](#language.oop5.abstract) because of its definition.

`ReflectionClass::IS_FINAL` `int`  
Indicates the class is [final](#language.oop5.final).

`ReflectionClass::IS_READONLY` `int`  
Indicates the class is [readonly](#language.oop5.basic.class.readonly).

`ReflectionClass::SKIP_INITIALIZATION_ON_SERIALIZE` `int`  
Indicates that `serialize` should not trigger initialization of a lazy object.

`ReflectionClass::SKIP_DESTRUCTOR` `int`  
Indicates an object destructor should not be called when resetting it as lazy.

</div>

# Changelog

| Version | Description                          |
|---------|--------------------------------------|
| 8.4.0   | The class constants are now typed.   |
| 8.0.0   | ReflectionClass::export was removed. |
