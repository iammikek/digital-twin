<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a prepared statement and, after the statement is executed, an associated result set.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

PDOStatement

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

string

</div>

<div data-wrapper="1" role="class">

queryString

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`queryString`  
Used query string.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `PDOStatement` implements IteratorAggregate now instead of Traversable. |
