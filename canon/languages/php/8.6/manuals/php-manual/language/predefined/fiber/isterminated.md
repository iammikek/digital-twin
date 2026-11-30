<!-- Source: PHP Documentation, php/doc-en, language/predefined/fiber/isterminated.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Fiber::isTerminated

Determines if the fiber has terminated

# Description

    bool Fiber::isTerminated()

# Parameters

# Return Values

Returns `true` only after the fiber has terminated, either by returning or throwing an exception; otherwise `false` is returned.
