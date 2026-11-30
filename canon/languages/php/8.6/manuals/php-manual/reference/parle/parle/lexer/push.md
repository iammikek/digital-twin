<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/lexer/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\Lexer::push

Add a lexer rule

# Description

    void Parle\Lexer::push(string $regex, int $id, [int $userId])

Push a pattern for lexeme recognition.

# Parameters

`regex`  
Regular expression used for token matching.

`id`  
Token id. If the lexer instance is meant to be used standalone, this can be an arbitrary number. If the lexer instance is going to be passed to the parser, it has to be an id returned by Parle\Parser::tokenid.

# Return Values
