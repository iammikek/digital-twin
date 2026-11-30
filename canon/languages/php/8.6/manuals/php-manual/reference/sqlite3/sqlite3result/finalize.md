<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3result/finalize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Result::finalize

Closes the result set

# Description

    true SQLite3Result::finalize()

Closes the result set.

# Parameters

# Return Values

# Errors/Exceptions

An Error is thrown if the method is called on an uninitialized object.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | This method now throws an Error exception if the object is not correct initialized. Previously, it returned `false`. |
