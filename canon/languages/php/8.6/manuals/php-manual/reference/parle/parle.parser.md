<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle.parser.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Parser class. Rules can be defined on the fly. Once finalized, a `Parle\Lexer` instance is required to deliver the token stream.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Parle\Parser

</div>

<div data-wrapper="1" role="class">

Parle\Parser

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

Parle\Parser::ACTION_ERROR

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\Parser::ACTION_SHIFT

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

Parle\Parser::ACTION_REDUCE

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

Parle\Parser::ACTION_GOTO

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\Parser::ACTION_ACCEPT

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

Parle\Parser::ERROR_SYNTAX

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Parle\Parser::ERROR_NON_ASSOCIATIVE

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

Parle\Parser::ERROR_UNKNOWN_TOKEN

</div>

<div data-wrapper="1" role="class">

2

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

action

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

reduceId

</div>

<div data-wrapper="1" role="class">

0

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Parle\Parser::ACTION_ERROR`  

`Parle\Parser::ACTION_SHIFT`  

`Parle\Parser::ACTION_REDUCE`  

`Parle\Parser::ACTION_GOTO`  

`Parle\Parser::ACTION_ACCEPT`  

`Parle\Parser::ERROR_SYNTAX`  

`Parle\Parser::ERROR_NON_ASSOCIATIVE`  

`Parle\Parser::ERROR_UNKNOWN_TOKEN`  

</div>

# Properties

<div data-wrapper="1" role="class">

`action`  
Current parser action that matches one of the action class constants, readonly.

`reduceId`  
Grammar rule id just processed in the reduce action. The value corresponds either to a token or to a production id. Readonly.

</div>
