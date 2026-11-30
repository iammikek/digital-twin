<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle.rlexer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Multistate lexer class. Lexemes can be defined on the fly. If the particular lexer instance is meant to be used with `Parle\RParser`, the token IDs need to be taken from there. Otherwise, arbitrary token IDs can be supplied. Note, that `Parle\Parser` is not compatible with this lexer.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Parle\RLexer

</div>

<div data-wrapper="1" role="class">

Parle\RLexer

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\RLexer::ICASE

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\RLexer::DOT_NOT_LF

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\RLexer::DOT_NOT_CRLF

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\RLexer::SKIP_WS

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\RLexer::MATCH_ZERO_LEN

</div>

<div data-wrapper="1" role="class">

16

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

bol

</div>

<div data-wrapper="1" role="class">

false

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

flags

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

state

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

marker

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

cursor

</div>

<div data-wrapper="1" role="class">

0

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Parle\RLexer::ICASE`  

`Parle\RLexer::DOT_NOT_LF`  

`Parle\RLexer::DOT_NOT_CRLF`  

`Parle\RLexer::SKIP_WS`  

`Parle\RLexer::MATCH_ZERO_LEN`  

</div>

# Properties

<div data-wrapper="1" role="class">

`bol`  
Start of input flag.

`flags`  
Lexer flags.

`state`  
Current lexer state, readonly.

`marker`  
Position of the latest token match, readonly.

`cursor`  
Current input offset, readonly.

</div>
