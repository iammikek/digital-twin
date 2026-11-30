<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-affected-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_affected_rows

Return the number of rows that were affected by the previous query

# Description

    int ibase_affected_rows([resource $link_identifier])

This function returns the number of rows that were affected by the previous query (INSERT, UPDATE or DELETE) that was executed from within the specified transaction context.

# Parameters

`link_identifier`  
A transaction context. If `link_identifier` is a connection resource, its default transaction is used.

# Return Values

Returns the number of rows as an integer.

# See Also

ibase_query

ibase_execute
