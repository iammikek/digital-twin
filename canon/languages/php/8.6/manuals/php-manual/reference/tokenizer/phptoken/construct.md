<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PhpToken::\_\_construct

Returns a new PhpToken object

# Description

<div data-wrapper="1" role="PhpToken">

final

</div>

<div data-wrapper="1" role="PhpToken">

public

</div>

<div data-wrapper="1" role="PhpToken">

PhpToken::\_\_construct

</div>

<div data-wrapper="1" role="PhpToken">

int

</div>

<div data-wrapper="1" role="PhpToken">

id

</div>

<div data-wrapper="1" role="PhpToken">

string

</div>

<div data-wrapper="1" role="PhpToken">

text

</div>

<div data-wrapper="1" role="PhpToken">

int

</div>

<div data-wrapper="1" role="PhpToken">

line

</div>

<div data-wrapper="1" role="PhpToken">

-1

</div>

<div data-wrapper="1" role="PhpToken">

int

</div>

<div data-wrapper="1" role="PhpToken">

pos

</div>

<div data-wrapper="1" role="PhpToken">

-1

</div>

Returns a new PhpToken object

# Parameters

`id`  
One of the T\_\* constants (see [???](#tokens)), or an ASCII codepoint representing a single-char token.

`text`  
The textual content of the token.

`line`  
The starting line number (1-based) of the token.

`pos`  
The starting position (0-based) in the tokenized string (the number of bytes).

# See Also

PhpToken::tokenize
