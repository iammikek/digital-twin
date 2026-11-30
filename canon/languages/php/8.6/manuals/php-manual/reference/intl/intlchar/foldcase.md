<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/foldcase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::foldCase

Perform case folding on a code point

# Description

    int IntlChar::foldCase(int $codepoint, [int $options = IntlChar::FOLD_CASE_DEFAULT])

The given character is mapped to its case folding equivalent; if the character has no case folding equivalent, the character itself is returned.

# Parameters

`codepoint`  

`options`  
Either `IntlChar::FOLD_CASE_DEFAULT` (default) or `IntlChar::FOLD_CASE_EXCLUDE_SPECIAL_I`.

# Return Values

Returns the *Simple_Case_Folding* of the code point, if any; otherwise the code point itself on success, or `null` on failure.
