<!-- Source: PHP Documentation, php/doc-en, reference/intl/intllistformatter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Formats, orders, and punctuates a list of items according to locale-specific rules. Requires ICU 67 or later.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IntlListFormatter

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

IntlListFormatter::TYPE_AND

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

IntlListFormatter::TYPE_OR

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

IntlListFormatter::TYPE_UNITS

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

IntlListFormatter::WIDTH_WIDE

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

IntlListFormatter::WIDTH_SHORT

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

IntlListFormatter::WIDTH_NARROW

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`IntlListFormatter::TYPE_AND`  
Formats a list using conjunction (e.g. "A, B, and C").

`IntlListFormatter::TYPE_OR`  
Formats a list using disjunction (e.g. "A, B, or C").

`IntlListFormatter::TYPE_UNITS`  
Formats a list of units (e.g. "3 ft, 7 in").

`IntlListFormatter::WIDTH_WIDE`  
Uses the widest (most verbose) list format, typically with conjunctions spelled out in full.

`IntlListFormatter::WIDTH_SHORT`  
Uses a short list format, typically using abbreviations.

`IntlListFormatter::WIDTH_NARROW`  
Uses the narrowest list format, with minimal punctuation.

</div>

# Changelog

| Version | Description          |
|---------|----------------------|
| 8.5.0   | The class was added. |
