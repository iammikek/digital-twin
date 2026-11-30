<!-- Source: PHP Documentation, php/doc-en, reference/parle/parle/rparser/sigil.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Parle\RParser::sigil

Retrieve a matching part of a rule

# Description

    string Parle\RParser::sigil([int $idx])

Retrieve a part of the match by a rule. This method is equivalent to the pseudo variable functionality in Bison.

# Parameters

`idx`  
Match index, zero based.

# Return Values

Returns a `string` with the matched part.
