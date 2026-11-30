<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/executereadcommand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::executeReadCommand

Execute a database command that reads

# Description

    MongoDB\Driver\Cursor MongoDB\Driver\Manager::executeReadCommand(string $db, MongoDB\Driver\Command $command, [array $options = null])

Selects a server according to the `"readPreference"` option and executes the command on that server.

This method will apply logic that is specific to commands that read (e.g. [distinct](https://www.mongodb.com/docs/manual/reference/command/distinct/)). Default values for the `"readPreference"` and `"readConcern"` options will be inferred from an active transaction (indicated by the `"session"` option), followed by the [connection URI](#mongodb-driver-manager.construct-uri).

# Parameters

`options`  
| Option | Type | Description |
|--------|------|-------------|

options

# Return Values

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors (e.g. invalid command).

# See Also

MongoDB\Driver\Command

MongoDB\Driver\Cursor

MongoDB\Driver\Manager::executeCommand

MongoDB\Driver\Manager::executeReadWriteCommand

MongoDB\Driver\Manager::executeWriteCommand

MongoDB\Driver\Server::executeReadCommand
