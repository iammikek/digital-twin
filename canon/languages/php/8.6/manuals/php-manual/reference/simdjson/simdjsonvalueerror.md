<!-- Source: PHP Documentation, php/doc-en, reference/simdjson/simdjsonvalueerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A `SimdJsonValueError` is thrown when the type of an argument to a function from simdjson is correct but the value of it is incorrect. E.g. when the JSON decoding `$depth` is not positive or the `$depth` is too large.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SimdJsonValueError

</div>

<div data-wrapper="1" role="class">

SimdJsonValueError

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

ValueError

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Changelog

| Version | Description |
|----|----|
| PHP 8.0.0 | `SimdJsonValueError` extends `ValueError` now instead of `Error`. |
