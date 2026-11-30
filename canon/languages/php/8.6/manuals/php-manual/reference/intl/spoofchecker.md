<!-- Source: PHP Documentation, php/doc-en, reference/intl/spoofchecker.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class is provided because Unicode contains large number of characters and incorporates the varied writing systems of the world and their incorrect usage can expose programs or systems to possible security attacks using characters similarity.

</div>

<div data-wrapper="1" role="class">

Provided methods allow to check whether an individual string is likely an attempt at confusing the reader (`spoof detection`), such as "pаypаl" spelled with Cyrillic 'а' characters.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Spoofchecker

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

Spoofchecker::SINGLE_SCRIPT_CONFUSABLE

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

Spoofchecker::MIXED_SCRIPT_CONFUSABLE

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

Spoofchecker::WHOLE_SCRIPT_CONFUSABLE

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

Spoofchecker::ANY_CASE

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

Spoofchecker::SINGLE_SCRIPT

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

Spoofchecker::INVISIBLE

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

Spoofchecker::CHAR_LIMIT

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

Spoofchecker::ASCII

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

Spoofchecker::HIGHLY_RESTRICTIVE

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

Spoofchecker::MODERATELY_RESTRICTIVE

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

Spoofchecker::MINIMALLY_RESTRICTIVE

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

Spoofchecker::UNRESTRICTIVE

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

Spoofchecker::SINGLE_SCRIPT_RESTRICTIVE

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

Spoofchecker::MIXED_NUMBERS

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

Spoofchecker::HIDDEN_OVERLAY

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

Spoofchecker::IGNORE_SPACE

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

Spoofchecker::CASE_INSENSITIVE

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

Spoofchecker::ADD_CASE_MAPPINGS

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

Spoofchecker::SIMPLE_CASE_INSENSITIVE

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Spoofchecker::SINGLE_SCRIPT_CONFUSABLE` `int`  

`Spoofchecker::MIXED_SCRIPT_CONFUSABLE` `int`  

`Spoofchecker::WHOLE_SCRIPT_CONFUSABLE` `int`  

`Spoofchecker::ANY_CASE` `int`  

`Spoofchecker::SINGLE_SCRIPT` `int`  

`Spoofchecker::INVISIBLE` `int`  

`Spoofchecker::CHAR_LIMIT` `int`  

`Spoofchecker::ASCII` `int`  

`Spoofchecker::HIGHLY_RESTRICTIVE` `int`  

`Spoofchecker::MODERATELY_RESTRICTIVE` `int`  

`Spoofchecker::MINIMALLY_RESTRICTIVE` `int`  

`Spoofchecker::UNRESTRICTIVE` `int`  

`Spoofchecker::SINGLE_SCRIPT_RESTRICTIVE` `int`  

`Spoofchecker::MIXED_NUMBERS` `int`  

`Spoofchecker::HIDDEN_OVERLAY` `int`  

`Spoofchecker::IGNORE_SPACE` `int`  

`Spoofchecker::CASE_INSENSITIVE` `int`  
Enables case-insensitive matching

`Spoofchecker::ADD_CASE_MAPPINGS` `int`  
Adds all case mappings for each element in the set

`Spoofchecker::SIMPLE_CASE_INSENSITIVE` `int`  
Enables case-insensitive matching

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Added `Spoofchecker::IGNORE_SPACE`, `Spoofchecker::CASE_INSENSITIVE`, `Spoofchecker::ADD_CASE_MAPPINGS`, `Spoofchecker::SIMPLE_CASE_INSENSITIVE`. |
| 8.4.0 | The class constants are now typed. |
| 7.3.0 | Class constants used by `Spoofchecker::setRestrictionLevel` such as `Spoofchecker::ASCII`, `Spoofchecker::HIGHLY_RESTRICTIVE`, `Spoofchecker::MODERATELY_RESTRICTIVE`, `Spoofchecker::MINIMALLY_RESTRICTIVE`, `Spoofchecker::UNRESTRICTIVE`, `Spoofchecker::SINGLE_SCRIPT_RESTRICTIVE` has been added. |
