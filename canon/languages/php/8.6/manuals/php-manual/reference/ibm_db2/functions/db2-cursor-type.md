<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-cursor-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_cursor_type

Returns the cursor type used by a statement resource

# Description

    int db2_cursor_type(resource $stmt)

Returns the cursor type used by a statement resource. Use this to determine if you are working with a forward-only cursor or scrollable cursor.

# Parameters

`stmt`  
A valid statement resource.

# Return Values

Returns either `DB2_FORWARD_ONLY` if the statement resource uses a forward-only cursor or `DB2_SCROLLABLE` if the statement resource uses a scrollable cursor.

# See Also

db2_prepare
