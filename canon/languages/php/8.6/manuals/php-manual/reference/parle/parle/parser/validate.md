<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/parser/validate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\Parser::validate

Validate input

# Description

    bool Parle\Parser::validate(string $data, Parle\Lexer $lexer)

Validate an input string. The string is parsed internally, thus this method is useful for the quick input validation.

# Parameters

`data`  
String to be validated.

`lexer`  
A lexer object containing the lexing rules prepared for the particular grammar.

# Return Values

Returns `bool` witnessing whether the input chimes or not with the defined rules.
