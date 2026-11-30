<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/enableextendedresultcodes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::enableExtendedResultCodes

Enables or disables the use of extended result codes

# Description

    bool SQLite3::enableExtendedResultCodes([bool $enable = true])

Enables or disables the use of extended result codes, which are then reported by SQLite3::lastErrorCode. SQLite3::lastExtendedErrorCode is not affected by this setting, and always returns the extended result code.

# Parameters

`enable`  
Whether to enable (`true`) or disable (`false`) the use of extended result codes.

# Return Values

# Examples

<div class="example">

<div class="title">

SQLite3::enableExtendedResultCodes example

</div>

```
<?php
$db = new SQLite3(':memory:');
$db->enableExceptions(true);
$db->exec('CREATE TABLE t (a INTEGER UNIQUE)');
$db->exec('INSERT INTO t VALUES (1)');

try {
    $db->exec('INSERT INTO t VALUES (1)');
} catch (Exception $e) {
}

// The primary result code (SQLITE_CONSTRAINT), then the extended result
// code (SQLITE_CONSTRAINT_UNIQUE).
var_dump($db->lastErrorCode(), $db->lastExtendedErrorCode());

// Once enabled, SQLite3::lastErrorCode() reports the extended result code
// as well.
$db->enableExtendedResultCodes();
var_dump($db->lastErrorCode());
?>

   
```

    int(19)
    int(2067)
    int(2067)

       

</div>

# See Also

SQLite3::lastExtendedErrorCode

SQLite3::lastErrorCode
