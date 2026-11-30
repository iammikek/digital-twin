<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/savepoint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::savepoint

mysqli_savepoint

Set a named transaction savepoint

# Description

    bool mysqli::savepoint(string $name)

:

    bool mysqli_savepoint(mysqli $mysql, string $name)

This function is identical to executing `` $mysqli->query("SAVEPOINT `$name`"); ``

# Parameters

`name`  
The identifier of the savepoint.

# Return Values

# See Also

`mysqli_release_savepoint`
