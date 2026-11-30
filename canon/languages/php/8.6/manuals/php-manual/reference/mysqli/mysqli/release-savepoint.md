<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/release-savepoint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::release_savepoint

mysqli_release_savepoint

Removes the named savepoint from the set of savepoints of the current transaction

# Description

    bool mysqli::release_savepoint(string $name)

:

    bool mysqli_release_savepoint(mysqli $mysql, string $name)

This function is identical to executing `` $mysqli->query("RELEASE SAVEPOINT `$name`"); ``. This function does not trigger commit or rollback.

# Parameters

`name`  
The identifier of the savepoint.

# Return Values

# See Also

`mysqli_savepoint`
