<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/lexer/callout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\Lexer::callout

Define token callback

# Description

    void Parle\Lexer::callout(int $id, callable $callback)

Define a callback to be invoked once lexer encounters a particular token.

# Parameters

`id`  
Token id.

`callback`  
Callable to be invoked. The callable doesn't receive any arguments and its return value is ignored.

# Return Values
