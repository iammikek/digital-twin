<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-auth-get-parameter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_auth_get_parameter

Retrieves authentication parameter

# Description

    string svn_auth_get_parameter(string $key)

Retrieves authentication parameter at `key`. For a list of valid keys and their meanings, consult the [authentication constants list](#svn.constants.auth).

# Parameters

`key`  
String key name. Use the [authentication constants](#svn.constants.auth) defined by this extension to specify a key.

# Return Values

Returns the string value of the parameter at `key`; returns `null` if parameter does not exist.

# Notes

# See Also

svn_auth_set_parameter

Authentication constants
