<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-query-service-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_query_service_status

Queries the status of a service

# Description

    array win32_query_service_status(string $servicename, [string $machine = null])

Queries the current status for a service, returning an array of information.

# Parameters

`servicename`  
The short name of the service.

`machine`  
The optional machine name. If omitted, the local machine will be used.

# Return Values

Returns an array consisting of the following information on success

Prior version 1.0.0

`ServiceType`  
The dwServiceType. See [Win32Service Service Type Bitmasks](#win32service.constants.servicetype).

`CurrentState`  
The dwCurrentState. See [Win32Service Service Status Constants](#win32service.constants.servicestatus).

`ControlsAccepted`  
Which service controls are accepted by the service. See [Win32Service Service Control Message Accepted Bitmasks](#win32service.constants.controlsaccepted).

`Win32ExitCode`  
If the service exited, the return code from the process. This value is equal to `WIN32_ERROR_SERVICE_SPECIFIC_ERROR` if the exit mode is not graceful. See [Win32Service error codes](#win32service.constants.errors) and `win32_set_service_exit_mode`

`ServiceSpecificExitCode`  
If the service exited with an error condition, the service specific code that is logged in the event log is visible here. This value is equal to the value defined by `win32_set_service_exit_code`

`CheckPoint`  
If the service is shutting down, holds the current check point number. This is used by the SCM as a kind of heart-beat to detect a wedged service process. The value of the check point is best interpreted in conjunction with the WaitHint value.

`WaitHint`  
If the service is shutting down it will set WaitHint to a checkpoint value that will indicate 100% completion. This can be used to implement a progress indicator.

`ProcessId`  
The Windows process identifier. If 0, the process is not running.

`ServiceFlags`  
The dwServiceFlags. See [Win32Service Service Flag Constants](#win32service.constants.serviceflag).

# Errors/Exceptions

A `ValueError` is thrown if the value of `servicename` parameter is empty.

# Changelog

| Version | Description |
|----|----|
| PECL win32service 1.0.0 | Throws a `ValueError` on invalid data in parameters, previously `false` was returned. |
| PECL win32service 1.0.0 | Throws a `Win32ServiceException` on error, previously a [Win32 Error Code](#win32service.constants.errors) was returned. |
| PECL win32service 1.0.0 | The return type is now `array`, previously it was `mixed`. |

# See Also

[Win32Service Predefined Constants](#win32service.constants)
