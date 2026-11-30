<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/rlexer/pushstate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\RLexer::pushState

Push a new start state

# Description

    int Parle\RLexer::pushState(string $state)

This lexer type can have more than one state machine. This allows you to lex different tokens depending on context, thus allowing simple parsing to take place. Once a state pushed, it can be used with a suitable Parle\RLexer::push signature variant.

# Parameters

`state`  
Name of the state.

# Return Values
