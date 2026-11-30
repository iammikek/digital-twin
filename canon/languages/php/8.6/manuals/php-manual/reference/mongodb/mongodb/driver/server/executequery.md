<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/executequery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::executeQuery

Execute a database query on this server

# Description

    MongoDB\Driver\Cursor MongoDB\Driver\Server::executeQuery(string $namespace, MongoDB\Driver\Query $query, [array $options = null])

Executes the query on this server.

Default values for the `"readPreference"` option and Query's `"readConcern"` option will be inferred from an active transaction (indicated by the `"session"` option), followed by the [connection URI](#mongodb-driver-manager.construct-uri).

# Parameters

`options`  
| Option | Type | Description |
|--------|------|-------------|

options

# Return Values

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors (e.g. invalid query operators).

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 2.0.0 | The `options` parameter no longer accepts a `MongoDB\Driver\ReadPreference` instance. |
| PECL mongodb 1.21.0 | Passing a `MongoDB\Driver\ReadPreference` object as `options` is deprecated and will be removed in 2.0. |
| PECL mongodb 1.4.0 | The third parameter is now an `options` array. For backwards compatibility, this parameter will still accept a `MongoDB\Driver\ReadPreference` object. |

# See Also

MongoDB\Driver\Cursor

MongoDB\Driver\Query

MongoDB\Driver\ReadPreference

MongoDB\Driver\Manager::executeQuery
