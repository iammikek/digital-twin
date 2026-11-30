<!-- Source: PHP Documentation, php/doc-en, reference/bc/bcmath.number.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A class for an arbitrary precision number. These objects support overloaded [arithmetic](#language.operators.arithmetic) and [comparison](#language.operators.comparison) operators.

</div>

> [!NOTE]
> This class is not affected by the [bcmath.scale](#ini.bcmath.scale) INI directive set in `php.ini`.

> [!NOTE]
> The behavior of an overloaded operator is the same as specifying `null` for the `scale` parameter on the corresponding method.

# Class synopsis

<div data-wrapper="1" role="class">

BcMath

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Number

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Stringable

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

value

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

scale

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`value`  
A string representation of an arbitrary precision number.

`scale`  
The scale value currently set on the object. For objects resulting from calculations, this value is automatically computed and set, unless the `scale` parameter was set in the calculation method.

</div>
