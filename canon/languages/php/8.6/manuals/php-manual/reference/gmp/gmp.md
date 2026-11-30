<!-- Source: PHP Documentation, php/doc-en, reference/gmp/gmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A GMP number. These objects support overloaded [arithmetic](#language.operators.arithmetic), [bitwise](#language.operators.bitwise) and [comparison](#language.operators.comparison) operators.

</div>

> [!NOTE]
> No object-oriented interface is provided to manipulate `GMP` objects. Please use the [procedural GMP API](#book.gmp).

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

GMP

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `GMP` is now marked final |
| 8.4.0 | A `GMP` object can now be cast to `bool`; an object representing `0` is cast to `false`, and any other value to `true`. Previously, casting to `bool` emitted an `E_RECOVERABLE_ERROR`. |
