<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-free-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_free_result

Frees resources associated with a result set

# Description

    bool db2_free_result(resource $stmt)

Frees the system and database resources that are associated with a result set. These resources are freed implicitly when a script finishes, but you can call `db2_free_result` to explicitly free the result set resources before the end of the script.

# Parameters

`stmt`  
A valid statement resource.

# Return Values

# See Also

db2_free_stmt
