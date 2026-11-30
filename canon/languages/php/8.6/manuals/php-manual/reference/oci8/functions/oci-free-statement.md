<!-- Source: PHP Documentation, php/doc-en, reference/oci8/functions/oci-free-statement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oci_free_statement

Frees all resources associated with statement or cursor

# Description

    bool oci_free_statement(resource $statement)

Frees resources associated with Oracle's cursor or statement, which was received from as a result of `oci_parse` or obtained from Oracle.

# Parameters

`statement`  
A valid OCI statement identifier.

# Return Values
