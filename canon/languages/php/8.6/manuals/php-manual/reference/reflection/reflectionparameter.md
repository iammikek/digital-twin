<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `ReflectionParameter` class retrieves information about function's or method's parameters.

</div>

<div data-wrapper="1" role="class">

To introspect function parameters, first create an instance of the `ReflectionFunction` or `ReflectionMethod` classes and then use their ReflectionFunctionAbstract::getParameters method to retrieve an array of parameters.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ReflectionParameter

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Reflector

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
Name of the parameter. Read-only, throws `ReflectionException` in attempt to write.

</div>

# Changelog

| Version | Description                              |
|---------|------------------------------------------|
| 8.0.0   | ReflectionParameter::export was removed. |
