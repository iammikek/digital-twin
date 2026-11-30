<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/quote.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::quote

Quotes a string for use in a query

# Description

    string PDO::quote(string $string, [int $type = PDO::PARAM_STR])

PDO::quote places quotes around the input string and escapes special characters within the input string, using a quoting style appropriate to the underlying driver.

If you are using this function to build SQL statements, you are *strongly* recommended to use PDO::prepare to prepare SQL statements with bound parameters instead of using PDO::quote to interpolate user input into an SQL statement. Prepared statements with bound parameters are not only more portable, more convenient, immune to SQL injection, but are often much faster to execute than interpolated queries, as both the server and client side can cache a compiled form of the query.

Not all PDO drivers implement this method (notably PDO_ODBC). Consider using prepared statements instead.

> [!CAUTION]
> The character set must be set either on the server level, or within the database connection itself (depending on the driver) for it to affect PDO::quote. See the [driver-specific documentation](#pdo.drivers) for more information.

# Parameters

`string`  
The string to be quoted.

`type`  
Provides a hint as to the type of data for drivers that have alternate quoting styles. For example `PDO_PARAM_LOB` will tell the driver to escape binary data.

# Return Values

Returns a quoted string that is theoretically safe to pass into an SQL statement. Returns `false` if the driver does not support quoting in this way.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | When using the SQLite driver, a PDOException is now thrown or a warning is emitted, depending on the error mode, if the `string` contains a null byte; previously the string was silently truncated at the null byte. |

# Examples

<div class="example">

<div class="title">

Quoting a normal string

</div>

```
<?php
$conn = new PDO('sqlite:/home/lynn/music.sql3');

/* Simple string */
$string = 'Nice';
print "Unquoted string: $string\n";
print "Quoted string: " . $conn->quote($string) . "\n";
?>

    
```

    Unquoted string: Nice
    Quoted string: 'Nice'

        

</div>

<div class="example">

<div class="title">

Quoting a dangerous string

</div>

```
<?php
$conn = new PDO('sqlite:/home/lynn/music.sql3');

/* Dangerous string */
$string = 'Naughty \' string';
print "Unquoted string: $string\n";
print "Quoted string:" . $conn->quote($string) . "\n";
?>

    
```

    Unquoted string: Naughty ' string
    Quoted string: 'Naughty '' string'

        

</div>

<div class="example">

<div class="title">

Quoting a complex string

</div>

```
<?php
$conn = new PDO('sqlite:/home/lynn/music.sql3');

/* Complex string */
$string = "Co'mpl''ex \"st'\"ring";
print "Unquoted string: $string\n";
print "Quoted string: " . $conn->quote($string) . "\n";
?>

    
```

    Unquoted string: Co'mpl''ex "st'"ring
    Quoted string: 'Co''mpl''''ex "st''"ring'

        

</div>

# See Also

PDO::prepare, PDOStatement::execute
