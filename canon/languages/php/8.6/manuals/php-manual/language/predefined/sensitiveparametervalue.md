<!-- Source: PHP Documentation, php/doc-en, language/predefined/sensitiveparametervalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `SensitiveParameterValue` class allows wrapping sensitive values to protect them against accidental exposure.

</div>

<div data-wrapper="1" role="class">

Values of parameters having the `SensitiveParameter` attribute will automatically be wrapped inside of a `SensitiveParameterValue` object within stack traces.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

SensitiveParameterValue

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

mixed

</div>

<div data-wrapper="1" role="class">

value

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`value`  
The sensitive value to be protected against accidental exposure.

</div>
