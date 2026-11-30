<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/executebulkwrite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::executeBulkWrite

Execute one or more write operations on this server

# Description

    MongoDB\Driver\WriteResult MongoDB\Driver\Server::executeBulkWrite(string $namespace, MongoDB\Driver\BulkWrite $bulk, [array $options = null])

Executes one or more write operations on this server.

A `MongoDB\Driver\BulkWrite` can be constructed with one or more write operations of varying types (e.g. updates, deletes, and inserts). The driver will attempt to send operations of the same type to the server in as few requests as possible to optimize round trips.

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

MongoDB\Driver\BulkWrite

objects may not be executed multiple times.

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 2.0.0 | The `options` parameter no longer accepts a `MongoDB\Driver\WriteConcern` instance. |
| PECL mongodb 1.21.0 | Passing a `MongoDB\Driver\WriteConcern` object as `options` is deprecated and will be removed in 2.0. |
| PECL mongodb 1.4.4 | `MongoDB\Driver\Exception\InvalidArgumentException` will be thrown if the `"session"` option is used in combination with an unacknowledged write concern. |
| PECL mongodb 1.4.0 | The third parameter is now an `options` array. For backwards compatibility, this parameter will still accept a `MongoDB\Driver\WriteConcern` object. |
| PECL mongodb 1.3.0 | `MongoDB\Driver\Exception\InvalidArgumentException` is now thrown if `bulk` does not contain any write operations. Previously, a `MongoDB\Driver\Exception\BulkWriteException` was thrown. |

# Notes

# See Also

MongoDB\Driver\BulkWrite

MongoDB\Driver\WriteResult

MongoDB\Driver\WriteConcern

MongoDB\Driver\Manager::executeBulkWrite
