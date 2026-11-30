<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_commit

Commit a transaction

# Description

    bool ibase_commit([resource $link_or_trans_identifier = null])

Commits a transaction.

# Parameters

`link_or_trans_identifier`  
If called without an argument, this function commits the default transaction of the default link. If the argument is a connection identifier, the default transaction of the corresponding connection will be committed. If the argument is a transaction identifier, the corresponding transaction will be committed.

# Return Values
