<!-- Source: PHP Documentation, php/doc-en, language/predefined/typeerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="exception">

A TypeError may be thrown when: The value being set for a class property does not match the property's corresponding declared type., The argument type being passed to a function does not match its corresponding declared parameter type., A value being returned from a function does not match the declared function return type.

</div>

# Class synopsis

<div data-wrapper="1" role="exception">

TypeError

</div>

<div data-wrapper="1" role="exception">

extends

</div>

<div data-wrapper="1" role="exception">

Error

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited methods

</div>

# Changelog

| Version | Description |
|----|----|
| 7.1.0 | In strict mode, passing an incorrect number of arguments to a built-in PHP function no longer results in a generic TypeError. Instead, a more specific ArgumentCountError, which extends TypeError, is thrown. |
