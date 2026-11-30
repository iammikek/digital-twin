<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-get-config.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_get_config

Returns the value of the specified configuration setting

# Description

    mixed sqlsrv_get_config(string $setting)

Returns the value of the specified configuration setting.

# Parameters

`setting`  
The name of the setting for which the value is returned. For a list of configurable settings, see `sqlsrv_configure`.

# Return Values

Returns the value of the specified setting. If an invalid setting is specified, `false` is returned.

# See Also

sqlsrv_configure
