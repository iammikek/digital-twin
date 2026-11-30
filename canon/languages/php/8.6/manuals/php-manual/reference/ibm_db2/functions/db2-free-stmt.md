<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-free-stmt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_free_stmt

Frees resources associated with the indicated statement resource

# Description

    bool db2_free_stmt(resource $stmt)

Frees the system and database resources that are associated with a statement resource. These resources are freed implicitly when a script finishes, but you can call `db2_free_stmt` to explicitly free the statement resources before the end of the script.

# Parameters

`stmt`  
A valid statement resource.

# Return Values

# See Also

db2_free_result
