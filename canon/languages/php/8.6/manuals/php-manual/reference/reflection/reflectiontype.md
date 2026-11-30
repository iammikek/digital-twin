<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiontype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionType` class reports information about a function's parameter/return type or a class's property type. The Reflection extension declares the following subtypes: `ReflectionNamedType` (as of PHP 7.1.0), `ReflectionUnionType` (as of PHP 8.0.0), `ReflectionIntersectionType` (as of PHP 8.1.0)

</div>

# Class synopsis

<div data-wrapper="1" role="class">

abstract

</div>

<div data-wrapper="1" role="class">

ReflectionType

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Stringable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `ReflectionType` has become abstract and `ReflectionType::isBuiltin` has been moved to `ReflectionNamedType::isBuiltin`. |
