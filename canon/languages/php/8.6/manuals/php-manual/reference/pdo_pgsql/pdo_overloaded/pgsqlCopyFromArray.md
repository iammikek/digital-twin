<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/pdo_overloaded/pgsqlCopyFromArray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::pgsqlCopyFromArray

Alias of

Pdo\Pgsql::copyFromArray

# Description

    bool PDO::pgsqlCopyFromArray(string $tableName, array $rows, [string $separator = "\t"], [string $nullAs = "\\\\N"], [string $fields = null])

Pdo\Pgsql::copyFromArray.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The `rows` parameter now also accepts a `Traversable`; previously only an `array` was accepted. |
