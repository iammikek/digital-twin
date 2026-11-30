<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/lastextendederrorcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::lastExtendedErrorCode

Returns the numeric extended result code of the most recent failed SQLite request

# Description

    int SQLite3::lastExtendedErrorCode()

Returns the numeric extended result code of the most recent failed SQLite request. Unlike SQLite3::lastErrorCode, this method always returns the extended result code, whether or not extended result codes have been enabled with SQLite3::enableExtendedResultCodes.

# Parameters

# Return Values

Returns an integer value representing the numeric extended result code of the most recent failed SQLite request.

# See Also

SQLite3::enableExtendedResultCodes

SQLite3::lastErrorCode

SQLite3::lastErrorMsg
