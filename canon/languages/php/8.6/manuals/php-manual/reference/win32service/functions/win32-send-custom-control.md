<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-send-custom-control.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_send_custom_control

Send a custom control to the service

# Description

    void win32_send_custom_control(string $servicename, int $control, [string $machine = null])

See [Microsoft ControlService function](https://docs.microsoft.com/en-us/windows/desktop/api/winsvc/nf-winsvc-controlservice) for more details

# Parameters

`servicename`  
The short name of the service.

`control`  
The custom contole value between 128 and 255.

`machine`  
Optional machine name. If omitted, the local machine is used.

# Return Values

Prior to version 1.0.0,

# Errors/Exceptions

Prior to version 1.0.0, if the control value is not between 128 and 255, this function emits an `E_ERROR` level error.

A `ValueError` is thrown if the value of `servicename` parameter is empty.

A `ValueError` is thrown if the value of `control` parameter is not between 128 and 255.

A `Win32ServiceException` is thrown on error.

# Changelog

| Version | Description |
|----|----|
| PECL win32service 1.0.0 | Throws a `ValueError` on invalid data in parameters, previously `false` was returned. |
| PECL win32service 1.0.0 | Throws a `Win32ServiceException` on error, previously a [Win32 Error Code](#win32service.constants.errors) was returned. |
| PECL win32service 1.0.0 | The return type is now `void`, previously it was `mixed`. |

# See Also

win32_start_service

win32_stop_service

win32_pause_service

win32_continue_service

Win32 Error Codes
