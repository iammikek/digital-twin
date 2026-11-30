<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionProperty` class reports information about class properties.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ReflectionProperty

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

ReflectionProperty::IS_STATIC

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

ReflectionProperty::IS_READONLY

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

ReflectionProperty::IS_PUBLIC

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

ReflectionProperty::IS_PROTECTED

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

ReflectionProperty::IS_PRIVATE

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

ReflectionProperty::IS_ABSTRACT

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

ReflectionProperty::IS_PROTECTED_SET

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

ReflectionProperty::IS_PRIVATE_SET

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

ReflectionProperty::IS_VIRTUAL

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

ReflectionProperty::IS_FINAL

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
Name of the property. Read-only, throws `ReflectionException` in attempt to write.

`class`  
Name of the class where the property is defined. Read-only, throws `ReflectionException` in attempt to write.

</div>

# Predefined Constants

## ReflectionProperty Modifiers

<div data-wrapper="1" role="class">

`ReflectionProperty::IS_STATIC` `int`  
Indicates [static](#language.oop5.static) properties. Prior to PHP 7.4.0, the value was `1`.

`ReflectionProperty::IS_READONLY` `int`  
Indicates [readonly](#language.oop5.properties.readonly-properties) properties. Available as of PHP 8.1.0.

`ReflectionProperty::IS_PUBLIC` `int`  
Indicates [public](#language.oop5.visibility) properties. Prior to PHP 7.4.0, the value was `256`.

`ReflectionProperty::IS_PROTECTED` `int`  
Indicates [protected](#language.oop5.visibility) properties. Prior to PHP 7.4.0, the value was `512`.

`ReflectionProperty::IS_PRIVATE` `int`  
Indicates [private](#language.oop5.visibility) properties. Prior to PHP 7.4.0, the value was `1024`.

`ReflectionProperty::IS_ABSTRACT` `int`  
Indicates the property is [abstract](#language.oop5.abstract). Available as of PHP 8.4.0.

`ReflectionProperty::IS_PROTECTED_SET` `int`  
Available as of PHP 8.4.0.

`ReflectionProperty::IS_PRIVATE_SET` `int`  
Available as of PHP 8.4.0.

`ReflectionProperty::IS_VIRTUAL` `int`  
Available as of PHP 8.4.0.

`ReflectionProperty::IS_FINAL` `int`  
Indicates the property is [final](#language.oop5.final). Available as of PHP 8.4.0.

</div>

> [!NOTE]
> The values of these constants may change between PHP versions. It is recommended to always use the constants and not rely on the values directly.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The class constants are now typed. |
| 8.4.0 | Added `ReflectionProperty::IS_VIRTUAL`, `ReflectionProperty::IS_PRIVATE_SET`, `ReflectionProperty::IS_PROTECTED_SET`, `ReflectionProperty::IS_ABSTRACT`, and `ReflectionProperty::IS_FINAL`. |
| 8.0.0 | ReflectionProperty::export was removed. |
