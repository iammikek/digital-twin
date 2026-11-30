<!-- Source: PHP Documentation, php/doc-en, reference/intl/dateformatter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Date Formatter is a concrete class that enables locale-dependent formatting/parsing of dates using pattern strings and/or canned patterns.

</div>

<div data-wrapper="1" role="class">

This class represents the ICU date formatting functionality. It allows users to display dates in a localized format or to parse strings into PHP date values using pattern strings and/or canned patterns.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IntlDateFormatter

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::FULL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::LONG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::MEDIUM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::SHORT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::NONE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::RELATIVE_FULL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::RELATIVE_LONG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::RELATIVE_MEDIUM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::RELATIVE_SHORT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::PATTERN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::GREGORIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlDateFormatter::TRADITIONAL

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description                         |
|---------|-------------------------------------|
| 8.4.0   | Added `IntlDateFormatter::PATTERN`. |

# See Also

<div data-wrapper="1" role="class">

[ICU Date formatter](https://unicode-org.github.io/icu-docs/apidoc/dev/icu4c/udat_8h.html) [ICU Date formats](https://unicode-org.github.io/icu/userguide/format_parse/datetime/#datetime-format-syntax)

</div>

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.4.0   | The class constants are now typed. |
