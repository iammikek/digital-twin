<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/executewritecommand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::executeWriteCommand

Execute a database command that writes on this server

# Description

    MongoDB\Driver\Cursor MongoDB\Driver\Server::executeWriteCommand(string $db, MongoDB\Driver\Command $command, [array $options = null])

Executes the command on this server.

This method will apply logic that is specific to commands that write (e.g. [drop](https://www.mongodb.com/docs/manual/reference/command/drop/)). The default value for the `"writeConcern"` option will be inferred from an active transaction (indicated by the `"session"` option), followed by the [connection URI](#mongodb-driver-manager.construct-uri).

> [!NOTE]
> This method is not intended to be used to execute [insert](https://www.mongodb.com/docs/manual/reference/command/insert/), [update](https://www.mongodb.com/docs/manual/reference/command/update/), or [delete](https://www.mongodb.com/docs/manual/reference/command/delete/) commands. Users are encouraged to use `MongoDB\Driver\Server::executeBulkWrite` for those operations.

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

# Notes

# See Also

MongoDB\Driver\Command

MongoDB\Driver\Cursor

MongoDB\Driver\Server::executeCommand

MongoDB\Driver\Server::executeReadCommand

MongoDB\Driver\Server::executeReadWriteCommand

MongoDB\Driver\Manager::executeWriteCommand
