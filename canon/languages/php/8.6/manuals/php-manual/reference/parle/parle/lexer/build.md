<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/lexer/build.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\Lexer::build

Finalize the lexer rule set

# Description

    void Parle\Lexer::build()

Rules, previously added with Parle\Lexer::push are finalized. This method call has to be done after all the necessary rules was pushed. The rule set becomes read only. The lexing can begin.

# Parameters

# Return Values
