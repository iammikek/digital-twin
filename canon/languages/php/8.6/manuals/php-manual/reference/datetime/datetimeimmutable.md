<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Representation of date and time.

</div>

<div data-wrapper="1" role="class">

This class behaves the same as `DateTime` except new objects are returned when modification methods such as `DateTime::modify` are called.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DateTimeImmutable

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

DateTimeInterface

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited constants

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The class constants are now typed. |
| 7.1.0 | The `DateTimeImmutable` constructor now includes the current microseconds in the constructed value. Before this, it would always initialise the microseconds to `0`. |
