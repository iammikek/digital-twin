<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-continue-service.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_continue_service

Resumes a paused service

# Description

    void win32_continue_service(string $servicename, [string $machine = null])

Resumes a paused, named service. Requires administrative privileges or an account with appropriate rights set in the service's ACL.

# Parameters

`servicename`  
The short name of the service.

`machine`  
Optional machine name. If omitted, the local machine is used.

# Return Values

Prior to version 1.0.0,

# Errors/Exceptions

A `ValueError` is thrown if the value of `servicename` parameter is empty.

A `Win32ServiceException` is thrown on error.

# Changelog

| Version | Description |
|----|----|
| PECL win32service 1.0.0 | Throws a `ValueError` on invalid data in parameters, previously `false` was returned. |
| PECL win32service 1.0.0 | Throws a `Win32ServiceException` on error, previously a [Win32 Error Code](#win32service.constants.errors) was returned. |
| PECL win32service 1.0.0 | The return type is now `void`, previously it was `mixed`. |
| PECL win32service 0.3.0 | This function does not longer require an administrator account if ACL is set for another account. |

# See Also

`win32_start_service`, `win32_stop_service`, `win32_pause_service`, `win32_send_custom_control`, [Win32 Error Codes](#win32service.constants.errors)
