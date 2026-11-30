<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/constants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Predefined Constants

`SQLITE3_ASSOC` (`int`)  
Specifies that the Sqlite3Result::fetchArray method shall return an array indexed by column name as returned in the corresponding result set.

`SQLITE3_NUM` (`int`)  
Specifies that the Sqlite3Result::fetchArray method shall return an array indexed by column number as returned in the corresponding result set, starting at column 0.

`SQLITE3_BOTH` (`int`)  
Specifies that the Sqlite3Result::fetchArray method shall return an array indexed by both column name and number as returned in the corresponding result set, starting at column 0.

`SQLITE3_INTEGER` (`int`)  
Represents the SQLite3 INTEGER storage class.

`SQLITE3_FLOAT` (`int`)  
Represents the SQLite3 REAL (FLOAT) storage class.

`SQLITE3_TEXT` (`int`)  
Represents the SQLite3 TEXT storage class.

`SQLITE3_BLOB` (`int`)  
Represents the SQLite3 BLOB storage class.

`SQLITE3_NULL` (`int`)  
Represents the SQLite3 NULL storage class.

`SQLITE3_OPEN_READONLY` (`int`)  
Specifies that the SQLite3 database be opened for reading only.

`SQLITE3_OPEN_READWRITE` (`int`)  
Specifies that the SQLite3 database be opened for reading and writing.

`SQLITE3_OPEN_CREATE` (`int`)  
Specifies that the SQLite3 database be created if it does not already exist.

`SQLITE3_DETERMINISTIC` (`int`)  
Specifies that a function created with `SQLite3::createFunction` is deterministic, i.e. it always returns the same result given the same inputs within a single SQL statement. (Available as of PHP 7.1.4.)
