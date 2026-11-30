<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/executereadwritecommand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::executeReadWriteCommand

Execute a database command that reads and writes

# Description

    MongoDB\Driver\Cursor MongoDB\Driver\Manager::executeReadWriteCommand(string $db, MongoDB\Driver\Command $command, [array $options = null])

Executes the command on the primary server.

This method will apply logic that is specific to commands that read and write (e.g. [aggregate](https://www.mongodb.com/docs/manual/reference/command/aggregate/)). Default values for the `"readConcern"` and `"writeConcern"` options will be inferred from an active transaction (indicated by the `"session"` option), followed by the [connection URI](#mongodb-driver-manager.construct-uri).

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

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.4.4 | `MongoDB\Driver\Exception\InvalidArgumentException` will be thrown if the `"session"` option is used in combination with an unacknowledged write concern. |

# See Also

MongoDB\Driver\Command

MongoDB\Driver\Cursor

MongoDB\Driver\Manager::executeCommand

MongoDB\Driver\Manager::executeReadCommand

MongoDB\Driver\Manager::executeWriteCommand

MongoDB\Driver\Server::executeReadWriteCommand
