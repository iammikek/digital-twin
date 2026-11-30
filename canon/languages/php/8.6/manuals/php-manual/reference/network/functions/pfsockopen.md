<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/pfsockopen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pfsockopen

Open persistent Internet or Unix domain socket connection

# Description

    resource pfsockopen(string $hostname, [int $port = -1], [int $error_code = null], [string $error_message = null], [float $timeout = null])

This function behaves exactly as `fsockopen` with the difference that the connection is not closed after the script finishes. It is the persistent version of `fsockopen`.

# Parameters

For parameter information, see the `fsockopen` documentation.

# Return Values

`pfsockopen` returns a file pointer which may be used together with the other file functions (such as `fgets`, `fgetss`, `fwrite`, `fclose`, and `feof`),.

# Changelog

| Version | Description                |
|---------|----------------------------|
| 8.0.0   | `timeout` is nullable now. |

# See Also

`fsockopen`
