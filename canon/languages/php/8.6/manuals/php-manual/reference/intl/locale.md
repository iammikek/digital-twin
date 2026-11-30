<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A "Locale" is an identifier used to get language, culture, or regionally-specific behavior from an API. PHP locales are organized and identified the same way that the CLDR locales used by ICU (and many vendors of Unix-like operating systems, the Mac, Java, and so forth) use. Locales are identified using RFC 4646 language tags (which use hyphen, not underscore) in addition to the more traditional underscore-using identifiers. Unless otherwise noted the functions in this class are tolerant of both formats.

</div>

<div data-wrapper="1" role="class">

Examples of identifiers include: en-US (English, United States), zh-Hant-TW (Chinese, Traditional Script, Taiwan), fr-CA, fr-FR (French for Canada and France respectively)

</div>

<div data-wrapper="1" role="class">

The Locale class (and related procedural functions) are used to interact with locale identifiers--to verify that an ID is well-formed, valid, etc. The extensions used by CLDR in UAX \#35 (and inherited by ICU) are valid and used wherever they would be in ICU normally.

</div>

<div data-wrapper="1" role="class">

Locales cannot be instantiated as objects. All of the functions/methods provided are static. Use Locale::getDefault and Locale::setDefault to read and write the default locale used by ICU.

</div>

<div data-wrapper="1" role="class">

The null or empty string obtains the "root" locale. The "root" locale is equivalent to "en_US_POSIX" in CLDR. Language tags (and thus locale identifiers) are case insensitive. There exists a canonicalization function to make case match the specification.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Locale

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

Locale::ACTUAL_LOCALE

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

Locale::VALID_LOCALE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

Locale::DEFAULT_LOCALE

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::LANG_TAG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::EXTLANG_TAG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::SCRIPT_TAG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::REGION_TAG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::VARIANT_TAG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::GRANDFATHERED_LANG_TAG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Locale::PRIVATE_TAG

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# See Also

<div data-wrapper="1" role="class">

[RFC 4646 - Tags for Identifying Languages](https://datatracker.ietf.org/doc/html/rfc4646), [RFC 4647 - Matching of Language Tags](https://datatracker.ietf.org/doc/html/rfc4647), [Unicode CLDR Project:Common Locale Data Repository](https://www.unicode.org/cldr/), [IANA Language Subtags Registry](https://www.iana.org/assignments/language-subtag-registry), [ICU User Guide - Locale](https://unicode-org.github.io/icu/userguide/locale/), [ICU Locale api](https://unicode-org.github.io/icu-docs/apidoc/dev/icu4c/uloc_8h.html)

</div>

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `Locale` methods now throw a ValueError when a locale argument contains null bytes. |
| 8.4.0 | The class constants are now typed. |
