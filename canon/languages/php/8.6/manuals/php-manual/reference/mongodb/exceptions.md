<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/exceptions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Exception classes

The class hierarchy for MongoDB exceptions is modeled after that of the [SPL Exceptions](#spl.exceptions). Base classes extend their SPL counterpart and all exception classes in the extension implement the `MongoDB\Driver\Exception\Exception` interface.

- `MongoDB\Driver\Exception\LogicException` (extends `LogicException`)

- `MongoDB\Driver\Exception\InvalidArgumentException` (extends `InvalidArgumentException`)

- `MongoDB\Driver\Exception\UnexpectedValueException` (extends `UnexpectedValueException`)

- `MongoDB\Driver\Exception\RuntimeException` (extends `RuntimeException`)

  - `MongoDB\Driver\Exception\ConnectionException`

    - `MongoDB\Driver\Exception\AuthenticationException`

    - `MongoDB\Driver\Exception\ConnectionTimeoutException`

    - `MongoDB\Driver\Exception\SSLConnectionException` (deprecated)

  - `MongoDB\Driver\Exception\EncryptionException`

  - `MongoDB\Driver\Exception\ServerException`

    - `MongoDB\Driver\Exception\BulkWriteCommandException`

    - `MongoDB\Driver\Exception\CommandException`

    - `MongoDB\Driver\Exception\ExecutionTimeoutException`

    - `MongoDB\Driver\Exception\WriteException` (deprecated)

      - `MongoDB\Driver\Exception\BulkWriteException`
