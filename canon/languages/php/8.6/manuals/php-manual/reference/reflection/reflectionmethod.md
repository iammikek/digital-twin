<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionMethod` class reports information about a method.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ReflectionMethod

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

ReflectionFunctionAbstract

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

ReflectionMethod::IS_STATIC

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

ReflectionMethod::IS_PUBLIC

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

ReflectionMethod::IS_PROTECTED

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

ReflectionMethod::IS_PRIVATE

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

ReflectionMethod::IS_ABSTRACT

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

ReflectionMethod::IS_FINAL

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

class

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`name`  
Method name

`class`  
Class name

</div>

# Predefined Constants

## ReflectionMethod Modifiers

<div data-wrapper="1" role="class">

`ReflectionMethod::IS_STATIC` `int`  
Indicates that the method is static. Prior to PHP 7.4.0, the value was `1`.

`ReflectionMethod::IS_PUBLIC` `int`  
Indicates that the method is public. Prior to PHP 7.4.0, the value was `256`.

`ReflectionMethod::IS_PROTECTED` `int`  
Indicates that the method is protected. Prior to PHP 7.4.0, the value was `512`.

`ReflectionMethod::IS_PRIVATE` `int`  
Indicates that the method is private. Prior to PHP 7.4.0, the value was `1024`.

`ReflectionMethod::IS_ABSTRACT` `int`  
Indicates that the method is abstract. Prior to PHP 7.4.0, the value was `2`.

`ReflectionMethod::IS_FINAL` `int`  
Indicates that the method is final. Prior to PHP 7.4.0, the value was `4`.

</div>

> [!NOTE]
> The values of these constants may change between PHP versions. It is recommended to always use the constants and not rely on the values directly.

# Changelog

| Version | Description                           |
|---------|---------------------------------------|
| 8.4.0   | The class constants are now typed.    |
| 8.0.0   | ReflectionMethod::export was removed. |
