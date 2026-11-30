<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-database.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_database

Specifies the databases within a session

# Description

    bool yaz_database(resource $id, string $databases)

This function allows you to change databases within a session by specifying one or more databases to be used in search, retrieval, etc. - overriding databases specified in call to `yaz_connect`.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

`databases`  
A string containing one or more databases. Multiple databases are separated by a plus sign `+`.

# Return Values
