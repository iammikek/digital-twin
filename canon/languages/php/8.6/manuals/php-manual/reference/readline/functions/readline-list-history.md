<!-- Source: PHP Documentation, php/doc-en, reference/readline/functions/readline-list-history.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readline_list_history

Lists the history

# Description

    array readline_list_history()

Gets the entire command line history.

This function is only available if the readline library PHP was built against provides history listing. This is always the case with GNU Readline and on Windows.

# Parameters

# Return Values

Returns an array of the entire command line history. The elements are indexed by integers starting at zero.
