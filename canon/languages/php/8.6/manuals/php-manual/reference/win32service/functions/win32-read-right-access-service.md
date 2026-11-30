<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-read-right-access-service.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_read_right_access_service

Read the service rights access for an username

# Description

    Win32Service\RightInfo win32_read_right_access_service(string $servicename, string $username, [string $machine = null])

Read the rights access for `username` on `servicename` service. Administrative privileges are required for this to succeed.

# Parameters

`servicename`  
The service name to read rights access.

`username`  
Read the rights access for `username`

`machine`  
The optional machine name on which you want to create a service. If omitted, it will use the local machine.

# Return Values

Return a `Win32Service\RightInfo` object.

# Errors/Exceptions

A `ValueError` is thrown if the value of `service` parameter is empty.

A `ValueError` is thrown if the value of `username` parameter is empty.

A `Win32ServiceException` is thrown on error.

# See Also

`win32_read_all_rights_access_service`, `win32_add_right_access_service`, `win32_remove_right_access_service`, [Win32 Rights constants](#win32service.constants.rights)
