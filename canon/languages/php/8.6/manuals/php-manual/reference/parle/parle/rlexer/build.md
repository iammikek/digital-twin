<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/rlexer/build.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\RLexer::build

Finalize the lexer rule set

# Description

    void Parle\RLexer::build()

Rules, previously added with Parle\RLexer::push are finalized. This method call has to be done after all the necessary rules was pushed. The rule set becomes read only. The lexing can begin.

# Parameters

# Return Values
