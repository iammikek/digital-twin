<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Representation of date and time.

</div>

<div data-wrapper="1" role="class">

This class behaves the same as `DateTimeImmutable`, except objects are modified itself when modification methods such as `DateTime::modify` are called.

</div>

> [!WARNING]
> Calling methods on objects of the class `DateTime` will change the information encapsulated in these objects, if you want to prevent that you will have to use `clone` operator to create a new object. Use `DateTimeImmutable` instead of `DateTime` to obtain this recommended behaviour by default.

# Class synopsis

<div data-wrapper="1" role="class">

DateTime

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
| 7.2.0 | The class constants of `DateTime` are now defined on `DateTimeInterface`. |
| 7.1.0 | The `DateTime` constructor now includes the current microseconds in the constructed value. Before this, it would always initialise the microseconds to `0`. |
