<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlbreakiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A “break iterator” is an ICU object that exposes methods for locating boundaries in text (e.g. word or sentence boundaries). The PHP `IntlBreakIterator` serves as the base class for all types of ICU break iterators. Where extra functionality is available, the intl extension may expose the ICU break iterator with suitable subclasses, such as `IntlRuleBasedBreakIterator` or `IntlCodePointBreakIterator`.

</div>

<div data-wrapper="1" role="class">

This class implements IteratorAggregate. Traversing an `IntlBreakIterator` yields non-negative integer values representing the successive locations of the text boundaries, expressed as UTF-8 code units (byte) counts, taken from the beginning of the text (which has the location `0`). The keys yielded by the iterator simply form the sequence of natural numbers `{0, 1, 2, …}`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IntlBreakIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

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

IntlBreakIterator::DONE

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

IntlBreakIterator::WORD_NONE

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

IntlBreakIterator::WORD_NONE_LIMIT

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

IntlBreakIterator::WORD_NUMBER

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

IntlBreakIterator::WORD_NUMBER_LIMIT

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

IntlBreakIterator::WORD_LETTER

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

IntlBreakIterator::WORD_LETTER_LIMIT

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

IntlBreakIterator::WORD_KANA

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

IntlBreakIterator::WORD_KANA_LIMIT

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

IntlBreakIterator::WORD_IDEO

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

IntlBreakIterator::WORD_IDEO_LIMIT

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

IntlBreakIterator::LINE_SOFT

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

IntlBreakIterator::LINE_SOFT_LIMIT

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

IntlBreakIterator::LINE_HARD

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

IntlBreakIterator::LINE_HARD_LIMIT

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

IntlBreakIterator::SENTENCE_TERM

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

IntlBreakIterator::SENTENCE_TERM_LIMIT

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

IntlBreakIterator::SENTENCE_SEP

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

IntlBreakIterator::SENTENCE_SEP_LIMIT

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`IntlBreakIterator::DONE` `int`  

`IntlBreakIterator::WORD_NONE` `int`  

`IntlBreakIterator::WORD_NONE_LIMIT` `int`  

`IntlBreakIterator::WORD_NUMBER` `int`  

`IntlBreakIterator::WORD_NUMBER_LIMIT` `int`  

`IntlBreakIterator::WORD_LETTER` `int`  

`IntlBreakIterator::WORD_LETTER_LIMIT` `int`  

`IntlBreakIterator::WORD_KANA` `int`  

`IntlBreakIterator::WORD_KANA_LIMIT` `int`  

`IntlBreakIterator::WORD_IDEO` `int`  

`IntlBreakIterator::WORD_IDEO_LIMIT` `int`  

`IntlBreakIterator::LINE_SOFT` `int`  

`IntlBreakIterator::LINE_SOFT_LIMIT` `int`  

`IntlBreakIterator::LINE_HARD` `int`  

`IntlBreakIterator::LINE_HARD_LIMIT` `int`  

`IntlBreakIterator::SENTENCE_TERM` `int`  

`IntlBreakIterator::SENTENCE_TERM_LIMIT` `int`  

`IntlBreakIterator::SENTENCE_SEP` `int`  

`IntlBreakIterator::SENTENCE_SEP_LIMIT` `int`  

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The class constants are now typed. |
| 8.0.0 | `IntlBreakIterator` implements IteratorAggregate now. Previously, Traversable was implemented instead. |
