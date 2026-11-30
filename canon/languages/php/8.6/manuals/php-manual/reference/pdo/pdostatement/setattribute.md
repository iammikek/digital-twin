<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/setattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::setAttribute

Set a statement attribute

# Description

    bool PDOStatement::setAttribute(int $attribute, mixed $value)

Sets an attribute on the statement. Currently, no generic attributes are set but only driver specific:

- `PDO::ATTR_CURSOR_NAME` (Firebird and ODBC specific): Set the name of the cursor for `UPDATE ... WHERE CURRENT OF`.

Note that driver specific attributes *must not* be used with other drivers.

# Parameters

`attribute`  
The attribute to modify.

`value`  
The value to set the `attribute`, might require a specific type depending on the attribute.

# Return Values

# Errors/Exceptions

As of PHP 8.5.0, when using the Firebird driver, a ValueError is thrown if the cursor name set via `PDO::ATTR_CURSOR_NAME` is too long.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | When using the Firebird driver, a ValueError is now thrown if the cursor name set via `PDO::ATTR_CURSOR_NAME` is too long. |

# See Also

PDO::getAttribute, PDO::setAttribute, PDOStatement::getAttribute
