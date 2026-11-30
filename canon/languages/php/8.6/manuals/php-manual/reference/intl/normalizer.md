<!-- Source: PHP Documentation, php/doc-en, reference/intl/normalizer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Normalization is a process that involves transforming characters and sequences of characters into a formally-defined underlying representation. This process is most important when text needs to be compared for sorting and searching, but it is also used when storing text to ensure that the text is stored in a consistent representation.

</div>

<div data-wrapper="1" role="class">

The Unicode Consortium has defined a number of normalization forms reflecting the various needs of applications: Normalization Form D (NFD) - Canonical Decomposition, Normalization Form C (NFC) - Canonical Decomposition followed by Canonical Composition, Normalization Form KD (NFKD) - Compatibility Decomposition, Normalization Form KC (NFKC) - Compatibility Decomposition followed by Canonical Composition The different forms are defined in terms of a set of transformations on the text, transformations that are expressed by both an algorithm and a set of data files.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Normalizer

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

Normalizer::FORM_D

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

Normalizer::NFD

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

Normalizer::FORM_KD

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

Normalizer::NFKD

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

Normalizer::FORM_C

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

Normalizer::NFC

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

Normalizer::FORM_KC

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

Normalizer::NFKC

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

Normalizer::FORM_KC_CF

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

Normalizer::NFKC_CF

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# See Also

<div data-wrapper="1" role="class">

[ Unicode Normalization ](https://unicode.org/reports/tr15/), [ Unicode Normalization FAQ ](https://unicode.org/faq/normalization.html), [ ICU User Guide - Normalization ](https://unicode-org.github.io/icu/userguide/transforms/normalization/), [ ICU API Reference - Normalization ](https://unicode-org.github.io/icu-docs/apidoc/dev/icu4c/unorm_8h.html)

</div>

# Changelog

| Version | Description                          |
|---------|--------------------------------------|
| 8.4.0   | The class constants are now typed.   |
| 8.0.0   | `Normalizer::NONE` has been removed. |
