<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/tokenlist/supports.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\TokenList::supports

Returns whether the given token is supported

# Description

    bool Dom\TokenList::supports(string $token)

Returns whether `token` is in the associated attribute's supported tokens.

# Parameters

`token`  
The token.

# Return Values

# Errors/Exceptions

Throws a TypeError when the attribute does not define a supported tokens list.
