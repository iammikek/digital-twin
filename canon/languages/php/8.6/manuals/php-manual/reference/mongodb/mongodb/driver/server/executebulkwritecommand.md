<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/executebulkwritecommand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::executeBulkWriteCommand

Execute write operations on this server using the bulkWrite command

# Description

    MongoDB\Driver\BulkWriteCommandResult MongoDB\Driver\Server::executeBulkWriteCommand(MongoDB\Driver\BulkWriteCommand $bulk, [array $options = null])

Executes one or more write operations on this server using the [bulkWrite](https://www.mongodb.com/docs/manual/reference/command/bulkWrite) command introduced in MongoDB 8.0.

A `MongoDB\Driver\BulkWriteCommand` can be constructed with one or more write operations of varying types (e.g. inserts, updates, and deletes). Each write operation may target a different collection.

The default value for the `"writeConcern"` option will be inferred from an active transaction (indicated by the `"session"` option), followed by the [connection URI](#mongodb-driver-manager.construct-uri).

# Parameters

`options`  
| Option | Type | Description |
|--------|------|-------------|

options

# Return Values

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

bulk

does not contain any write operations.

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

bulk

has already been executed.

MongoDB\Driver\BulkWriteCommand

objects may not be executed multiple times.

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# See Also

MongoDB\Driver\BulkWriteCommand

MongoDB\Driver\BulkWriteCommandResult

MongoDB\Driver\WriteConcern

MongoDB\Driver\Manager::executeBulkWriteCommand
