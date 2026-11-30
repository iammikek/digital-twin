<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/aborttransaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::abortTransaction

Aborts a transaction

# Description

    void MongoDB\Driver\Session::abortTransaction()

Terminates the multi-document transaction and rolls back any data changes made by the operations within the transaction. That is, the transaction ends without saving any of the changes made by the operations in the transaction.

# Parameters

# Return Values

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

if the transaction could not be aborted (e.g. a transaction was not started).

# See Also

MongoDB\Driver\Manager::startSession

MongoDB\Driver\Session::commitTransaction

MongoDB\Driver\Session::startTransaction
