<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-drop-db.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_drop_db

Drops a database

# Description

    bool ibase_drop_db([resource $connection = null])

This functions drops a database that was opened by either `ibase_connect` or `ibase_pconnect`. The database is closed and deleted from the server.

# Parameters

`connection`  
An InterBase link identifier. If omitted, the last opened link is assumed.

# Return Values

# See Also

ibase_connect

ibase_pconnect
