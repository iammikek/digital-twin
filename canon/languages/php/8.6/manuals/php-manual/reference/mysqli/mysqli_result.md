<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents the result set obtained from a query against the database.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

mysqli_result

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

current_field

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

field_count

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

lengths

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

num_rows

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

type

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`type`  
Stores whether the result is buffered or unbuffered as an `int` (`MYSQLI_STORE_RESULT` or `MYSQLI_USE_RESULT`, respectively).

</div>

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `mysqli_result` implements IteratorAggregate now. Previously, Traversable was implemented instead. |
