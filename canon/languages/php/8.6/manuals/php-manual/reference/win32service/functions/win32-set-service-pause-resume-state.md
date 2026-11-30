<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-set-service-pause-resume-state.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_set_service_pause_resume_state

Define or return the pause/resume capability for the current running service

# Description

    bool win32_set_service_pause_resume_state([bool $state = true])

If `state` parameter is provided, the pause/resume capability is changed.

> [!CAUTION]
> This function work only in "cli" SAPI and in the Windows service running context. On other SAPI this function is disabled.

# Parameters

`state`  
`true` for enable the service pause/resume capability. `false` for disable the service pause/resume capability.

# Return Values

Return the current or old pause/resume capability state.

# Errors/Exceptions

Prior to version 1.0.0, if the SAPI is not `"cli"`, this function emits an `E_ERROR` level error.

As of version 1.0.0, will throw a `Win32ServiceException` if SAPI is not `"cli"`

# Changelog

| Version | Description |
|----|----|
| PECL win32service 1.0.0 | Throws a `ValueError` on invalid data in parameters, previously `false` was returned. |
| PECL win32service 1.0.0 | Throws a `Win32ServiceException` on error, previously a [Win32 Error Code](#win32service.constants.errors) was returned. |

# See Also

win32_start_service_ctrl_dispatcher

win32_set_service_status

win32_set_service_exit_code
