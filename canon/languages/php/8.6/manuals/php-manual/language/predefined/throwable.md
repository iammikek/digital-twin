<!-- Source: PHP Documentation, php/doc-en, language/predefined/throwable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Throwable is the base interface for any object that can be thrown via a [`throw`](#control-structures.throw) statement, including Error and Exception.

</div>

> [!NOTE]
> PHP classes cannot implement the Throwable interface directly, and must instead extend Exception.

# Interface synopsis

<div data-wrapper="1" role="class">

Throwable

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Stringable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Changelog

| Version | Description                          |
|---------|--------------------------------------|
| 8.0.0   | Throwable implements Stringable now. |
