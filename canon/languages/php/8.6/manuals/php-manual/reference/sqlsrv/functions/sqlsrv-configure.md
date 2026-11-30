<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_configure

Changes the driver error handling and logging configurations

# Description

    bool sqlsrv_configure(string $setting, mixed $value)

Changes the driver error handling and logging configurations.

# Parameters

`setting`  
The name of the setting to set. The possible values are "WarningsReturnAsErrors", "LogSubsystems", and "LogSeverity".

`value`  
The value of the specified setting. The following table shows possible values:

| Setting | Options |
|----|----|
| WarningsReturnAsErrors | 1 (`true`) or 0 (`false`) |
| LogSubsystems | SQLSRV_LOG_SYSTEM_ALL (-1) SQLSRV_LOG_SYSTEM_CONN (2) SQLSRV_LOG_SYSTEM_INIT (1) SQLSRV_LOG_SYSTEM_OFF (0) SQLSRV_LOG_SYSTEM_STMT (4) SQLSRV_LOG_SYSTEM_UTIL (8) |
| LogSeverity | SQLSRV_LOG_SEVERITY_ALL (-1) SQLSRV_LOG_SEVERITY_ERROR (1) SQLSRV_LOG_SEVERITY_NOTICE (4) SQLSRV_LOG_SEVERITY_WARNING (2) |

Error and Logging Setting Options

# Return Values

# See Also

SQLSRV Error Handling

.

Logging SQLSRV Activity

.
