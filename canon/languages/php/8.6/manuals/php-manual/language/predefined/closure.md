<!-- Source: PHP Documentation, php/doc-en, language/predefined/closure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Class used to represent [anonymous functions](#functions.anonymous).

</div>

<div data-wrapper="1" role="class">

Anonymous functions yield objects of this type. This class has methods that allow further control of the anonymous function after it has been created.

</div>

<div data-wrapper="1" role="class">

Besides the methods listed here, this class also has an `__invoke` method. This is for consistency with other classes that implement [calling magic](#language.oop5.magic.invoke), as this method is not used for calling the function.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Closure

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The output of Closure::\_\_debugInfo now includes the name, line, and file of the closure. |

# Notes

> [!NOTE]
> `Closure` objects cannot be serialized as closures may contain bound variables and a specific execution context. Attempting to serialize a closure will throw an Exception.
