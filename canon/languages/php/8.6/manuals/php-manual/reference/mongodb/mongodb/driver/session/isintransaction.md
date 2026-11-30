<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/isintransaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::isInTransaction

Returns whether a multi-document transaction is in progress

# Description

    bool MongoDB\Driver\Session::isInTransaction()

Returns whether a multi-document transaction is currently in progress for this session. A transaction is considered "in progress" if it has been started but has not been committed or aborted.

# Parameters

# Return Values

Returns `true` if a transaction is currently in progress for this session, and `false` otherwise.

# Errors/Exceptions

# See Also

MongoDB\Driver\Session::getTransactionState
