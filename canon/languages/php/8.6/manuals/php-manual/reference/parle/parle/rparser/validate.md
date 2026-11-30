<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/rparser/validate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\RParser::validate

Validate input

# Description

    bool Parle\RParser::validate(string $data, Parle\RLexer $lexer)

Validate an input string. The string is parsed internally, thus this method is useful for the quick input validation.

# Parameters

`data`  
String to be validated.

`lexer`  
A lexer object containing the lexing rules prepared for the particular grammar.

# Return Values

Returns `bool` whitnessing whether the input chimes or not with the defined rules.
