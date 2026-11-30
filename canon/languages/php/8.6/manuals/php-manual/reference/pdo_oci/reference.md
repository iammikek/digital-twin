<!-- Source: PHP Documentation, php/doc-en, reference/pdo_oci/reference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO_OCI DSN

Connecting to Oracle databases

# Description

The PDO_OCI Data Source Name (DSN) is composed of the following elements:

DSN prefix  
The DSN prefix is `oci:`.

`dbname` (Oracle Instant Client)  
The URI for the Oracle Instant Client connection takes the form of `dbname=//hostname:port-number/database`. If you are connecting to a database defined in `tnsnames.ora`, use only the name of the database: `dbname=database`.

`charset`  
The client-side character set for the current environment handle.

# Examples

<div class="example">

<div class="title">

PDO_OCI DSN examples

</div>

The following examples show a PDO_OCI DSN for connecting to Oracle databases:

    // Connect to a database defined in tnsnames.ora
    oci:dbname=mydb

    // Connect using the Oracle Instant Client
    oci:dbname=//localhost:1521/mydb

           

</div>
