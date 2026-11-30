<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class provides an alternative to `token_get_all`. While the function returns tokens either as a single-character string, or an array with a token ID, token text and line number, `PhpToken::tokenize` normalizes all tokens into PhpToken objects, which makes code operating on tokens more memory efficient and readable.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

PhpToken

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Stringable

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

id

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

text

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

line

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

pos

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`id`  
One of the T\_\* constants, or an ASCII codepoint representing a single-char token.

`text`  
The textual content of the token.

`line`  
The starting line number (1-based) of the token.

`pos`  
The starting position (0-based) in the tokenized string (the number of bytes).

</div>
