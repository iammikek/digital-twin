<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclassconstant.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionClassConstant` class reports information about a class constant.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ReflectionClassConstant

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

ReflectionClassConstant::IS_PUBLIC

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

ReflectionClassConstant::IS_PROTECTED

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

ReflectionClassConstant::IS_PRIVATE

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

ReflectionClassConstant::IS_FINAL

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

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

class

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`name`  
Name of the class constant. Read-only, throws `ReflectionException` in attempt to write.

`class`  
Name of the class where the class constant is defined. Read-only, throws `ReflectionException` in attempt to write.

</div>

# Predefined Constants

## ReflectionClassConstant Modifiers

<div data-wrapper="1" role="class">

`ReflectionClassConstant::IS_PUBLIC` `int`  
Indicates [public](#language.oop5.visibility) constants. Prior to PHP 7.4.0, the value was `256`.

`ReflectionClassConstant::IS_PROTECTED` `int`  
Indicates [protected](#language.oop5.visibility) constants. Prior to PHP 7.4.0, the value was `512`.

`ReflectionClassConstant::IS_PRIVATE` `int`  
Indicates [private](#language.oop5.visibility) constants. Prior to PHP 7.4.0, the value was `1024`.

`ReflectionClassConstant::IS_FINAL` `int`  
Indicates [final](#language.oop5.final) constants. Available as of PHP 8.1.0.

</div>

> [!NOTE]
> The values of these constants may change between PHP versions. It is recommended to always use the constants and not rely on the values directly.

# Changelog

| Version | Description                                  |
|---------|----------------------------------------------|
| 8.4.0   | The class constants are now typed.           |
| 8.0.0   | ReflectionClassConstant::export was removed. |
