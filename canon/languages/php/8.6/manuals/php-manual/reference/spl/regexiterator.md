<!-- Source: PHP Documentation, php/doc-en, reference/spl/regexiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This iterator can be used to filter another iterator based on a regular expression.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

RegexIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

FilterIterator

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

RegexIterator::USE_KEY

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

RegexIterator::INVERT_MATCH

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

RegexIterator::MATCH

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

RegexIterator::GET_MATCH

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

RegexIterator::ALL_MATCHES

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

RegexIterator::SPLIT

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

RegexIterator::REPLACE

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

null

</div>

<div data-wrapper="1" role="class">

replacement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

## RegexIterator operation modes

<div data-wrapper="1" role="class">

`RegexIterator::ALL_MATCHES`  
Return all matches for the current entry (see `preg_match_all`).

`RegexIterator::GET_MATCH`  
Return the first match for the current entry (see `preg_match`).

`RegexIterator::MATCH`  
Only execute match (filter) for the current entry (see `preg_match`).

`RegexIterator::REPLACE`  
Replace the current entry (see `preg_replace`; Not fully implemented yet)

`RegexIterator::SPLIT`  
Returns the split values for the current entry (see `preg_split`).

</div>

## RegexIterator Flags

<div data-wrapper="1" role="class">

`RegexIterator::USE_KEY`  
Special flag: Match the entry key instead of the entry value.

`RegexIterator::INVERT_MATCH`  
Inverts the return value of RegexIterator::accept.

</div>

# Properties

<div data-wrapper="1" role="class">

`replacement`  

</div>

# Changelog

| Version | Description |
|---------|-------------|
