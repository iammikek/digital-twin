<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_close

Close a connection to an InterBase database

# Description

    bool ibase_close([resource $connection_id = null])

Closes the link to an InterBase database that's associated with a connection id returned from `ibase_connect`. Default transaction on link is committed, other transactions are rolled back.

# Parameters

`connection_id`  
An InterBase link identifier returned from `ibase_connect`. If omitted, the last opened link is assumed.

# Return Values

# See Also

ibase_connect

ibase_pconnect
